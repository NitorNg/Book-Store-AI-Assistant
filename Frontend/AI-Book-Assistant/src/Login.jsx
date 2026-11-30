import React from "react";
import useLogin from "../hooks/useLogin.js";

export default function Login() {
  const { setEmail, setPassword, handleLogin } = useLogin();

  return (
    <div className="flex flex-col justify-center items-center h-screen">

      <form onSubmit={handleLogin} className=" flex flex-col gap-4 shadow-lg w-100 h-150 bg-[#F7F8F4] px-6 pt-8 rounded-4xl" id="login">
        

          <h1 className="font-bold text-2xl self-center"> Welcome! </h1>  
          <h2 className="font-light">Login to chat with our assistant</h2>

        <label htmlFor="email">Email:</label>
        <input
          className="shadow-md rounded-3xl pl-5 py-4 bg-white"
          id="email"
          type="email"
          onChange={(e) => setEmail(e.target.value)}
          placeholder="Email"
        ></input>
        
        <label htmlFor="password">Password:</label>
        <input
          className="shadow-md rounded-3xl pl-5 py-4 bg-white"
          id="password"
          type="password"
          onChange={(e) => setPassword(e.target.value)}
          placeholder="Password"
        ></input>
          <div><span>Dont Have an Account? </span> <a href="http://localhost:5173/register" className="font-light underline text-gray-700">Register Here</a></div>
          <button form="login" className="border w-fit mx-auto text-white bg-[#2F5233] px-5 py-4 rounded-2xl" type="submit">Login</button>
      </form>
    </div>
  );
}
