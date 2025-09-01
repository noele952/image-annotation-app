import { useEffect, useState } from "react";
import { getImages, saveLabels } from "./api";
import ImageScroller from "./ImageScroller";
import LabelSelector from "./LabelSelector";

function App() {
  const [images, setImages] = useState([]);
  const [index, setIndex] = useState(0);
  const [selected, setSelected] = useState([]);

  useEffect(() => {
    getImages().then(setImages);
  }, []);

  const save = () => {
    if (!images.length) return;
    saveLabels(images[index].image_id, selected).then(() => {
      setSelected([]); // reset selected labels
    });
  };

  const next = () => {
    if (index < images.length - 1) setIndex(i => i + 1);
    else alert("All images labeled! 🎉");
  };

  if (!images.length) return <p>Loading...</p>;

  return (
    <div style={{ textAlign: "center", marginTop: "20px" }}>
      <ImageScroller url={images[index].url} next={next} />
      <LabelSelector labels={images[index].labels} selected={selected} setSelected={setSelected} />
      <button onClick={save} style={{ marginTop: "10px" }}>Save</button>
    </div>
  );
}

export default App;

