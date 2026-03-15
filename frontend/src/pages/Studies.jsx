import React, { useState, useEffect } from 'react';
import { StudyAPI, SiteAPI } from '../services/api';

const Studies = () => {
  const [studies, setStudies] = useState([]);
  const [sites, setSites] = useState([]);

  const [studyId, setStudyId] = useState('');
  const [studyName, setStudyName] = useState('');
  const [siteIdFk, setSiteIdFk] = useState('');

  const [error, setError] = useState(null);

  useEffect(() => {
    fetchStudies();
    fetchSites();
  }, []);

  const fetchStudies = async () => {
    try {
      const response = await StudyAPI.getAll();
      setStudies(response.data);
    } catch (err) {
      console.error(err);
      setError('Failed to fetch studies.');
    }
  };

  const fetchSites = async () => {
    try {
      const response = await SiteAPI.getAll();
      setSites(response.data);
    } catch (err) {
      console.error(err);
    }
  };

  const handleCreate = async (e) => {
    e.preventDefault();
    try {
      await StudyAPI.create({
        study_id_pk: studyId,
        study_name: studyName,
        site_id_fk: siteIdFk
      });
      setStudyId('');
      setStudyName('');
      setSiteIdFk('');
      setError(null);
      fetchStudies();
    } catch (err) {
      console.error(err);
      setError(err.response?.data?.detail || 'Failed to create study.');
    }
  };

  const handleDelete = async (idToDelete) => {
    try {
      await StudyAPI.delete(idToDelete);
      fetchStudies();
    } catch (err) {
      console.error(err);
      setError('Failed to delete study.');
    }
  };

  return (
    <div className="p-4 bg-white rounded shadow-md mt-4">
      <h2 className="text-2xl font-bold mb-4">Studies Management</h2>

      {error && <div className="bg-red-100 text-red-700 p-2 rounded mb-4">{error}</div>}

      <form onSubmit={handleCreate} className="mb-8 p-4 border rounded bg-gray-50 flex flex-col gap-4">
        <h3 className="text-lg font-semibold mb-2">Create New Study</h3>
        <div className="flex gap-4">
          <input
            type="text"
            placeholder="Study ID"
            className="border p-2 rounded w-1/4"
            value={studyId}
            onChange={(e) => setStudyId(e.target.value)}
            required
          />
          <input
            type="text"
            placeholder="Study Name"
            className="border p-2 rounded flex-1"
            value={studyName}
            onChange={(e) => setStudyName(e.target.value)}
            required
          />
          <select
            className="border p-2 rounded w-1/4"
            value={siteIdFk}
            onChange={(e) => setSiteIdFk(e.target.value)}
            required
          >
            <option value="" disabled>Select a Site</option>
            {sites.map(s => (
              <option key={s.site_id_pk} value={s.site_id_pk}>{s.site_name} ({s.site_id_pk})</option>
            ))}
          </select>
        </div>
        <div className="flex justify-end">
           <button type="submit" className="bg-purple-600 text-white px-6 py-2 rounded hover:bg-purple-700">Create</button>
        </div>
      </form>

      <div>
        <h3 className="text-lg font-semibold mb-2">Study List</h3>
        <table className="min-w-full bg-white border">
          <thead>
            <tr>
              <th className="py-2 px-4 border-b text-left">Study ID</th>
              <th className="py-2 px-4 border-b text-left">Study Name</th>
              <th className="py-2 px-4 border-b text-left">Site ID (FK)</th>
              <th className="py-2 px-4 border-b text-right">Actions</th>
            </tr>
          </thead>
          <tbody>
            {studies.length === 0 ? (
              <tr><td colSpan="4" className="py-4 text-center text-gray-500">No studies found.</td></tr>
            ) : (
              studies.map(s => (
                <tr key={s.study_id_pk} className="hover:bg-gray-50">
                  <td className="py-2 px-4 border-b font-mono">{s.study_id_pk}</td>
                  <td className="py-2 px-4 border-b">{s.study_name}</td>
                  <td className="py-2 px-4 border-b text-gray-600">{s.site_id_fk}</td>
                  <td className="py-2 px-4 border-b text-right">
                    <button onClick={() => handleDelete(s.study_id_pk)} className="text-red-600 hover:text-red-800">Delete</button>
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

export default Studies;
