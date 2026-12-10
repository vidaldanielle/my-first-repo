function Header({ count }) {
  return (
    <header>
      <h1>HR Policy Search</h1>
      {typeof count === "number" && <p>Nahanap: {count}</p>}
    </header>
  );
}

export default Header;