import React, { useState } from 'react';
import { FileAPI } from '../services/api';

const Files = () => {
  const [file, setFile] = useState(null);
  const [uploading, setUploading] = useState(false);
  const [uploadedFile, setUploadedFile] = useState(null);
  const [error, setError] = useState(null);

  const handleFileChange = (e) => {
    if (e.target.files && e.target.files.length > 0) {
      setFile(e.target.files[0]);
    }
  };

  const handleUpload = async (e) => {
    e.preventDefault();
    if (!file) return;

    setUploading(true);
    setError(null);
    setUploadedFile(null);

    const formData = new FormData();
    formData.append('file', file);

    try {
      const response = await FileAPI.upload(formData);
      const data = response.data;
      setUploadedFile({
        filename: data.filename,
        originalName: data.original_filename,
        downloadUrl: null // Will be fetched when clicked
      });
      setFile(null);
      // Reset the file input
      e.target.reset();
    } catch (err) {
      console.error(err);
      setError(err.response?.data?.detail || 'Failed to upload file. Ensure GCS credentials are set.');
    } finally {
      setUploading(false);
    }
  };

  const handleDownload = async (filename) => {
    try {
      const response = await FileAPI.getDownloadUrl(filename);
      // Open the signed URL in a new tab
      window.open(response.data.download_url, '_blank');
    } catch (err) {
        console.error(err);
        alert("Failed to generate download URL.");
    }
  };

  return (
    <div className="p-4 bg-white rounded shadow-md mt-4">
      <h2 className="text-2xl font-bold mb-4">Files Management (GCS)</h2>

      {error && <div className="bg-red-100 text-red-700 p-2 rounded mb-4">{error}</div>}

      <form onSubmit={handleUpload} className="mb-8 p-4 border rounded bg-gray-50">
        <h3 className="text-lg font-semibold mb-2">Upload a File</h3>
        <div className="flex gap-4 items-center">
          <input
            type="file"
            onChange={handleFileChange}
            className="border p-2 rounded flex-1"
            required
          />
          <button
            type="submit"
            disabled={!file || uploading}
            className="bg-indigo-600 text-white px-6 py-2 rounded hover:bg-indigo-700 disabled:bg-indigo-300"
          >
            {uploading ? 'Uploading...' : 'Upload'}
          </button>
        </div>
      </form>

      {uploadedFile && (
        <div className="mt-8 p-4 border rounded bg-green-50 border-green-200">
          <h3 className="text-lg font-semibold text-green-800 mb-2">File Uploaded Successfully!</h3>
          <div className="flex justify-between items-center">
            <div>
                <p><span className="font-semibold text-gray-700">Original Name:</span> {uploadedFile.originalName}</p>
                <p className="text-sm text-gray-500 font-mono mt-1"><span className="font-semibold text-gray-700 font-sans">GCS Path:</span> {uploadedFile.filename}</p>
            </div>
            <button
              onClick={() => handleDownload(uploadedFile.filename)}
              className="bg-green-600 text-white px-4 py-2 rounded hover:bg-green-700"
            >
              Download File
            </button>
          </div>
        </div>
      )}
    </div>
  );
};

export default Files;
