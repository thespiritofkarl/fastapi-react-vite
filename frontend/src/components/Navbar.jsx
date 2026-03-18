import React from 'react';
import { Link } from 'react-router-dom';

const Navbar = () => {
  return (
    <nav className="bg-gray-800 text-white p-4">
      <div className="container mx-auto flex justify-between items-center">
        <Link to="/" className="text-xl font-bold">FastAPI + React Template</Link>
        <div className="space-x-4">
          <Link to="/users" className="hover:text-gray-300">Users</Link>
          <Link to="/sites" className="hover:text-gray-300">Sites</Link>
          <Link to="/studies" className="hover:text-gray-300">Studies</Link>
          <Link to="/files" className="hover:text-gray-300">Files</Link>
        </div>
      </div>
    </nav>
  );
};

export default Navbar;
