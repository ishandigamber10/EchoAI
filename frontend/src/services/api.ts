const API_BASE = "http://127.0.0.1:8000";

export async function cloneVoice(
  audio: File,
  text: string
): Promise<Blob> {
  const formData = new FormData();

  formData.append("audio", audio);
  formData.append("text", text);

  const response = await fetch(`${API_BASE}/api/clone`, {
    method: "POST",
    body: formData,
  });

  if (!response.ok) {
    const error = await response.text();
    throw new Error(error);
  }

  return await response.blob();
}

export async function healthCheck() {
  const response = await fetch(`${API_BASE}/api/health`);

  if (!response.ok) {
    throw new Error("Backend Offline");
  }

  return response.json();
}