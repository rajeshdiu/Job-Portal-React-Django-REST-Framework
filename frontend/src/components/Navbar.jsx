import { Link } from "react-router-dom";

export default function Navbar() {
  return (
    <div className="navbar">
      <div>
        <Link to="/jobs">Jobs</Link>
        <Link to="/notifications">Notifications</Link>
      </div>
      <Link to="/login">Logout</Link>
    </div>
  );
}
