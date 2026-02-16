import React, { useState } from "react";
import { createJob } from "../api";
import { useNavigate } from "react-router-dom";

export default function CreateJob() {
  const [form, setForm] = useState({});
  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();
    await createJob(form);
    alert("Job created!");
    navigate("/jobs");
  };

  return (
    <div>
      <h2>Create Job</h2>
      <form onSubmit={handleSubmit}>
        <input
          placeholder="Title"
          onChange={(e) => setForm({ ...form, title: e.target.value })}
        />
        <textarea
          placeholder="Description"
          onChange={(e) =>
            setForm({ ...form, description: e.target.value })
          }
        />
        <button type="submit">Create</button>
      </form>
    </div>
  );
}
