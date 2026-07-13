// src/audio/wavEncoder.ts

export class WavEncoder {
  /**
   * Merge multiple Float32Array chunks into one
   */
  static mergeBuffers(
    buffers: Float32Array[],
    totalLength: number
  ): Float32Array {
    const result = new Float32Array(totalLength);

    let offset = 0;

    for (const buffer of buffers) {
      result.set(buffer, offset);
      offset += buffer.length;
    }

    return result;
  }

  /**
   * Downsample audio
   * Example:
   * 48000 Hz -> 16000 Hz
   */
  static downsample(
    buffer: Float32Array,
    inputRate: number,
    outputRate: number
  ): Float32Array {

    if (outputRate === inputRate) {
      return buffer;
    }

    if (outputRate > inputRate) {
      throw new Error(
        "Output sample rate must be lower than input sample rate."
      );
    }

    const ratio = inputRate / outputRate;

    const newLength = Math.round(buffer.length / ratio);

    const result = new Float32Array(newLength);

    let offsetResult = 0;
    let offsetBuffer = 0;

    while (offsetResult < result.length) {

      const nextOffsetBuffer = Math.round(
        (offsetResult + 1) * ratio
      );

      let accum = 0;
      let count = 0;

      for (
        let i = offsetBuffer;
        i < nextOffsetBuffer && i < buffer.length;
        i++
      ) {
        accum += buffer[i];
        count++;
      }

      result[offsetResult] = accum / count;

      offsetResult++;
      offsetBuffer = nextOffsetBuffer;
    }

    return result;
  }

  /**
   * Encode PCM Float32 into 16-bit WAV
   */
  static encode(
    samples: Float32Array,
    sampleRate: number
  ): Blob {

    const buffer = new ArrayBuffer(
      44 + samples.length * 2
    );

    const view = new DataView(buffer);

    this.writeString(view, 0, "RIFF");

    view.setUint32(
      4,
      36 + samples.length * 2,
      true
    );

    this.writeString(view, 8, "WAVE");

    this.writeString(view, 12, "fmt ");

    view.setUint32(16, 16, true);

    view.setUint16(20, 1, true);

    view.setUint16(22, 1, true);

    view.setUint32(
      24,
      sampleRate,
      true
    );

    view.setUint32(
      28,
      sampleRate * 2,
      true
    );

    view.setUint16(32, 2, true);

    view.setUint16(34, 16, true);

    this.writeString(view, 36, "data");

    view.setUint32(
      40,
      samples.length * 2,
      true
    );

    this.floatTo16BitPCM(
      view,
      44,
      samples
    );

    return new Blob(
      [view],
      {
        type: "audio/wav",
      }
    );
  }

  private static floatTo16BitPCM(
    view: DataView,
    offset: number,
    input: Float32Array
  ) {

    for (
      let i = 0;
      i < input.length;
      i++, offset += 2
    ) {

      const sample = Math.max(
        -1,
        Math.min(1, input[i])
      );

      view.setInt16(
        offset,
        sample < 0
          ? sample * 0x8000
          : sample * 0x7fff,
        true
      );
    }
  }

  private static writeString(
    view: DataView,
    offset: number,
    text: string
  ) {

    for (let i = 0; i < text.length; i++) {
      view.setUint8(
        offset + i,
        text.charCodeAt(i)
      );
    }
  }
}