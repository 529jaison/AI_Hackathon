function normalize(value = "") {
  return value.toLowerCase().replaceAll(" ", "-");
}

function StatusBadge({ value }) {
  return <span className={`badge badge-${normalize(value)}`}>{value}</span>;
}

export default StatusBadge;
