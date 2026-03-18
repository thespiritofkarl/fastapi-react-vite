import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Layout from './components/Layout';
import Home from './pages/Home';
import Users from './pages/Users';
import Sites from './pages/Sites';
import Studies from './pages/Studies';
import Files from './pages/Files';
import './index.css';

function App() {
  return (
    <Router>
      <Layout>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/users" element={<Users />} />
          <Route path="/sites" element={<Sites />} />
          <Route path="/studies" element={<Studies />} />
          <Route path="/files" element={<Files />} />
        </Routes>
      </Layout>
    </Router>
  );
}

export default App;
