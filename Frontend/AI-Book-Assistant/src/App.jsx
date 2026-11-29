import React from "react";
import useChat from '../hooks/useChat.js'
import "./index.css";
import { IoArrowUp } from "react-icons/io5";
import { GoDotFill } from "react-icons/go";

function App() {

  const {message, setMessage, handleSubmit, messageList} = useChat()
  console.log("messageList:", messageList);

  return (
    <div className="flex justify-center items-center h-screen bg-gray-100"> {/* Background Div */}

      <div className="flex flex-col justify-between w-120 h-190 bg-white rounded-3xl overflow-hidden">
        {/*     FIRST    */}
        <div className="flex justify-start items-center w-full h-25 bg-linear-to-r from-[#2F5233] to-[#3F6B43] mx-auto gap-3 pl-4">
          <img src="./public/lexi.png" className="w-15 bg-white rounded-full"></img>

          <div className="flex flex-col">
          <span className="text-white font-base text-xl font-semibold">Lexi</span>
          <div className="flex items-center">
            <GoDotFill color="#8BE39A"/>
            <div className="text-white text-sm"> Online Bookstore Assistant</div>
          </div>

          </div>
        </div>

        {/*     MIDDLE    */}
        <div className="flex flex-col gap-4 h-150 overflow-y-auto py-5 px-4 bg-[#F7F8F4]">
          {messageList.map((m, i) => {
            return (
              <div className="flex">

                {m.role == "assistant" ? 
              <div> 
                <img src="./public/lexi.png" className="w-11"></img>
              </div> : ""}

              <div
                key={i}
                className={`max-w-[70%] font-light rounded-2xl w-fit p-3 text-base ${m.role == "user" ? "ml-auto bg-[#2F5233] text-white rounded-br-none" : "mr-auto bg-[#EEF0EA] text-[#1B2418] rounded-bl-none"}`}
                >
                
                {m.text}
              </div>
              </div>
            );
          })}
        </div>

        {/*     LAST    */}
        <div className="flex justify-between h-20 border-t border-gray-200 bg-white ">
          <form className="flex items-center" onSubmit={handleSubmit}>
            <input
              className="pl-5 w-[24rem] p-4 focus:outline-none bg-[#E3E7DF] rounded-full ml-6 mr-4"
              type="text"
              placeholder="Write a message"
              value={message}
              onChange={(e) => setMessage(e.target.value)}
            ></input>
            <button type="submit" className="rounded-full p-3 bg-[#2F5233] ">
              <IoArrowUp size={25} color="white"/>
            </button>
          </form>
        </div>
      </div>
    </div>
  );
}

export default App;
