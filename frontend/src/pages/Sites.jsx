import React, { useState, useEffect } from 'react';
import { SiteAPI } from '../services/api';

const Sites = () => {
  const [sites, setSites] = useState([]);
  const [siteId, setSiteId] = useState('');
  const [siteName, setSiteName] = useState('');
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchSites();
  }, []);

  const fetchSites = async () => {
    try {
      const response = await SiteAPI.getAll();
      setSites(response.data);
    } catch (err) {
      console.error(err);
      setError('Failed to fetch sites.');
    }
  };

  const handleCreate = async (e) => {
    e.preventDefault();
    try {
      await SiteAPI.create({ site_id_pk: siteId, site_name: siteName });
      setSiteId('');
      setSiteName('');
      setError(null);
      fetchSites();
    } catch (err) {
      console.error(err);
      setError(err.response?.data?.detail || 'Failed to create site.');
    }
  };

  const handleDelete = async (idToDelete) => {
    try {
      await SiteAPI.delete(idToDelete);
      fetchSites();
    } catch (err) {
      console.error(err);
      setError('Failed to delete site.');
    }
  };

  return (
    <div className="p-4 bg-white rounded shadow-md mt-4">
      <h2 className="text-2xl font-bold mb-4">Sites Management</h2>

      {error && <div className="bg-red-100 text-red-700 p-2 rounded mb-4">{error}</div>}

      <form onSubmit={handleCreate} className="mb-8 p-4 border rounded bg-gray-50">
        <h3 className="text-lg font-semibold mb-2">Create New Site</h3>
        <div className="flex gap-4">
          <input
            type="text"
            placeholder="Site ID"
            className="border p-2 rounded w-1/3"
            value={siteId}
            onChange={(e) => setSiteId(e.target.value)}
            required
          />
          <input
            type="text"
            placeholder="Site Name"
            className="border p-2 rounded flex-1"
            value={siteName}
            onChange={(e) => setSiteName(e.target.value)}
            required
          />
          <button type="submit" className="bg-green-600 text-white px-4 py-2 rounded hover:bg-green-700">Create</button>
        </div>
      </form>

      <div>
        <h3 className="text-lg font-semibold mb-2">Site List</h3>
        <table className="min-w-full bg-white border">
          <thead>
            <tr>
              <th className="py-2 px-4 border-b text-left">Site ID</th>
              <th className="py-2 px-4 border-b text-left">Site Name</th>
              <th className="py-2 px-4 border-b text-right">Actions</th>
            </tr>
          </thead>
          <tbody>
            {sites.length === 0 ? (
              <tr><td colSpan="3" className="py-4 text-center text-gray-500">No sites found.</td></tr>
            ) : (
              sites.map(s => (
                <tr key={s.site_id_pk} className="hover:bg-gray-50">
                  <td className="py-2 px-4 border-b font-mono">{s.site_id_pk}</td>
                  <td className="py-2 px-4 border-b">{s.site_name}</td>
                  <td className="py-2 px-4 border-b text-right">
                    <button onClick={() => handleDelete(s.site_id_pk)} className="text-red-600 hover:text-red-800">Delete</button>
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

export default Sites;
