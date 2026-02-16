import React, { useEffect, useState } from "react";
import { getJobs } from "../api";
import { Link } from "react-router-dom";

export default function Jobs() {
  const [jobs, setJobs] = useState([]);

  useEffect(() => {
    fetchJobs();
  }, []);

  const fetchJobs = async () => {
    const { data } = await getJobs();
    setJobs(data);
  };

  return (
    <div>
      <h2>Jobs</h2>
      <Link to="/create-job">Create Job</Link>
      <ul>
        {jobs.map((job) => (
          <li key={job.id}>
            <Link to={`/jobs/${job.id}`}>{job.title}</Link>
          </li>
        ))}
      </ul>
    </div>
  );
}
