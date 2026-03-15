import React, { useState, useEffect } from 'react';
import { UserAPI } from '../services/api';

const Users = () => {
  const [users, setUsers] = useState([]);
  const [email, setEmail] = useState('');
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchUsers();
  }, []);

  const fetchUsers = async () => {
    try {
      const response = await UserAPI.getAll();
      setUsers(response.data);
    } catch (err) {
      console.error(err);
      setError('Failed to fetch users.');
    }
  };

  const handleCreate = async (e) => {
    e.preventDefault();
    try {
      await UserAPI.create({ email });
      setEmail('');
      setError(null);
      fetchUsers();
    } catch (err) {
      console.error(err);
      setError(err.response?.data?.detail || 'Failed to create user.');
    }
  };

  const handleDelete = async (emailToDelete) => {
    try {
      await UserAPI.delete(emailToDelete);
      fetchUsers();
    } catch (err) {
      console.error(err);
      setError('Failed to delete user.');
    }
  };

  return (
    <div className="p-4 bg-white rounded shadow-md mt-4">
      <h2 className="text-2xl font-bold mb-4">Users Management</h2>

      {error && <div className="bg-red-100 text-red-700 p-2 rounded mb-4">{error}</div>}

      <form onSubmit={handleCreate} className="mb-8 p-4 border rounded bg-gray-50">
        <h3 className="text-lg font-semibold mb-2">Create New User</h3>
        <div className="flex gap-4">
          <input
            type="email"
            placeholder="User Email"
            className="border p-2 rounded flex-1"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            required
          />
          <button type="submit" className="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700">Create</button>
        </div>
      </form>

      <div>
        <h3 className="text-lg font-semibold mb-2">User List</h3>
        <table className="min-w-full bg-white border">
          <thead>
            <tr>
              <th className="py-2 px-4 border-b text-left">Email</th>
              <th className="py-2 px-4 border-b text-right">Actions</th>
            </tr>
          </thead>
          <tbody>
            {users.length === 0 ? (
              <tr><td colSpan="2" className="py-4 text-center text-gray-500">No users found.</td></tr>
            ) : (
              users.map(u => (
                <tr key={u.email} className="hover:bg-gray-50">
                  <td className="py-2 px-4 border-b">{u.email}</td>
                  <td className="py-2 px-4 border-b text-right">
                    <button onClick={() => handleDelete(u.email)} className="text-red-600 hover:text-red-800">Delete</button>
                  </td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>
    </div>
  );
};

export default Users;
