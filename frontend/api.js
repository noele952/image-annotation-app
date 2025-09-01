// API helper functions to call backend

export const getImages = async () => {
  const res = await fetch("http://localhost:8000/images"); // FastAPI backend URL
  if (!res.ok) throw new Error("Failed to fetch images");
  return res.json();
};

export const saveLabels = async (image_id, selected_labels) => {
  const res = await fetch("http://localhost:8000/save_labels", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ image_id, selected_labels })
  });
  if (!res.ok) throw new Error("Failed to save labels");
  return res.json();
};
