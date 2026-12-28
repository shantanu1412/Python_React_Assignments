
function Badge({ side }) {
  const color = side === "BUY" ? "green" : "red";

  return (
    <span style={{ color, fontWeight: "bold" }}>
      {side}
    </span>
  );
}

export default Badge;
