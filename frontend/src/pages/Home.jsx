import React from 'react';

const Home = () => {
  return (
    <div className="bg-white p-8 rounded shadow-md mt-10">
      <h1 className="text-3xl font-bold mb-4">Welcome to the Dashboard</h1>
      <p className="text-gray-700">
        This is a template application using FastAPI (backend) and React + Vite + Tailwind (frontend).
        It connects to Google BigQuery via SQLAlchemy and follows a Layered Design Pattern.
      </p>
      <div className="mt-6 flex space-x-4">
         <a href="/users" className="bg-blue-500 hover:bg-blue-600 text-white px-4 py-2 rounded">Manage Users</a>
         <a href="/sites" className="bg-green-500 hover:bg-green-600 text-white px-4 py-2 rounded">Manage Sites</a>
         <a href="/studies" className="bg-purple-500 hover:bg-purple-600 text-white px-4 py-2 rounded">Manage Studies</a>
         <a href="/files" className="bg-indigo-500 hover:bg-indigo-600 text-white px-4 py-2 rounded">Manage Files</a>
      </div>
    </div>
  );
};

export default Home;
