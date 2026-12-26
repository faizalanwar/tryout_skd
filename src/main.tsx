import React from 'react';
import ReactDOM from 'react-dom/client';
import App from './App';
import { applyTvClass } from './services/tv';
import './index.css';

applyTvClass();

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);
