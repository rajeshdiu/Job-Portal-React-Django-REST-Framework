import React, { useEffect, useState } from "react";
import {
  getNotifications,
  markAsRead,
  markAllRead,
} from "../api";

export default function Notifications() {
  const [notifications, setNotifications] = useState([]);

  useEffect(() => {
    fetchNotifications();
  }, []);

  const fetchNotifications = async () => {
    const { data } = await getNotifications();
    setNotifications(data);
  };

  const handleRead = async (id) => {
    await markAsRead(id);
    fetchNotifications();
  };

  return (
    <div>
      <h2>Notifications</h2>
      <button onClick={markAllRead}>Mark All Read</button>
      <ul>
        {notifications.map((n) => (
          <li key={n.id}>
            {n.message}
            {!n.is_read && (
              <button onClick={() => handleRead(n.id)}>
                Mark as Read
              </button>
            )}
          </li>
        ))}
      </ul>
    </div>
  );
}
