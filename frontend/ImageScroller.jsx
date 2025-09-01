function ImageScroller({ url, next }) {
  return (
    <div>
      <img src={url} alt="to label" style={{ maxWidth: "600px", marginBottom: "10px" }} />
      <br />
      <button onClick={next}>Next</button>
    </div>
  );
}

export default ImageScroller;
