import { StrictMode} from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import App from './App.jsx'
import Login from './Login.jsx'
import Register from './Register.jsx'
import {createBrowserRouter, RouterProvider, Navigate} from 'react-router'

function ProtectedRoute ({children}) {
  const token = localStorage.getItem("token")

  if (!token) {
    return <Navigate to="/login" replace/>
  }
  return children
}
const router = createBrowserRouter([
  {path: "/login", element: <Login/>},
  {path: "/", element: 
  <ProtectedRoute>
    <App/>
  </ProtectedRoute>},
  {path: "/register", element: <Register/>}
])

createRoot(document.getElementById('root')).render(
  <StrictMode>
      <RouterProvider router={router}/>
  </StrictMode>,
)
