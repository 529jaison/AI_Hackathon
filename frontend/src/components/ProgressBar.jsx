function ProgressBar({ value }) {
  return (
    <div className="progress-track" aria-label={`${value}% complete`}>
      <span style={{ width: `${Math.min(value, 100)}%` }} />
    </div>
  );
}

export default ProgressBar;
