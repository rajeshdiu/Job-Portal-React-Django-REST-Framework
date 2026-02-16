import React, { useEffect, useState } from "react";
import API from "./api";

const JobList = () => {
  const [jobs, setJobs] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  // Fetch jobs from API
  useEffect(() => {
    API.get("jobs/")
      .then((res) => {
        setJobs(res.data);
        setLoading(false);
      })
      .catch((err) => {
        console.error("Error fetching jobs:", err);
        setError("Failed to load jobs.");
        setLoading(false);
      });
  }, []);

  if (loading) return <p style={{ textAlign: "center" }}>Loading jobs...</p>;
  if (error) return <p style={{ textAlign: "center", color: "red" }}>{error}</p>;

  return (
    <div style={{ maxWidth: "900px", margin: "20px auto" }}>
      <h2 style={{ textAlign: "center", marginBottom: "20px" }}>Available Jobs</h2>
      {jobs.length === 0 ? (
        <p style={{ textAlign: "center" }}>No jobs found.</p>
      ) : (
        jobs.map((job) => (
          <div
            key={job.id}
            style={{
              border: "1px solid #ddd",
              padding: "15px",
              marginBottom: "15px",
              borderRadius: "8px",
              boxShadow: "0 2px 5px rgba(0,0,0,0.1)",
              transition: "all 0.2s ease",
            }}
          >
            <h3 style={{ marginBottom: "10px" }}>{job.title}</h3>
            <p>{job.description}</p>
            <p>
              <strong>Location:</strong> {job.location}
            </p>
            <p>
              <strong>Salary:</strong> {job.salary} BDT
            </p>
            <p>
              <strong>Type:</strong> {job.job_type === "full" ? "Full Time" : job.job_type === "part" ? "Part Time" : "Remote"}
            </p>
            <p>
              <strong>Deadline:</strong> {job.deadline}
            </p>
          </div>
        ))
      )}
    </div>
  );
};

export default JobList;
