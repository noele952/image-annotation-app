function LabelSelector({ labels, selected, setSelected }) {
  return (
    <div style={{ margin: "10px 0" }}>
      {labels.map(label => (
        <label key={label} style={{ display: "block", margin: "5px 0" }}>
          <input
            type="checkbox"
            checked={selected.includes(label)}
            onChange={() =>
              setSelected(s =>
                s.includes(label) ? s.filter(l => l !== label) : [...s, label]
              )
            }
          />
          {" "}{label}
        </label>
      ))}
    </div>
  );
}

export default LabelSelector;
