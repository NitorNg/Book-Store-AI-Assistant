import React from "react";
import useChat from '../hooks/useChat.js'
import "./index.css";
import { IoIosSend } from "react-icons/io";

function App() {

  const {message, setMessage, handleSubmit, messageList} = useChat()
  console.log("messageList:", messageList);

  return (
    <div className="flex justify-center items-center h-screen "> {/* Background Div */}

      <div className="flex flex-col justify-between border border-gray-500 w-140 h-190 bg-white rounded-md">
        {/*     FIRST    */}
        <div className="flex justify-center items-center w-[95%] h-20 bg-linear-to-r from-lime-900 to-lime-800 rounded-xl mx-auto mt-2">
          <span className="">Lexi - Bookstore Assistant</span>
        </div>

        {/*     MIDDLE    */}
        <div className="flex flex-col gap-3 h-150 overflow-y-auto pt-5 mx-2">
          {messageList.map((m, i) => {
            return (
              <div
                key={i}
                className={`max-w-3/4  rounded-lg w-fit p-3 ${m.role == "user" ? "ml-auto bg-lime-900 text-white/90" : "mr-auto bg-gray-200"}`}
              >
                {m.text}
              </div>
            );
          })}
        </div>

        {/*     LAST    */}
        <div className="flex justify-between h-20 border-t border-gray-200">
          <form className="flex items-center" onSubmit={handleSubmit}>
            <input
              className="pl-3 w-130 h-full focus:outline-none"
              type="text"
              placeholder="Write a message"
              value={message}
              onChange={(e) => setMessage(e.target.value)}
            ></input>
            <button type="submit">
              <IoIosSend size={39} />
            </button>
          </form>
        </div>
      </div>
    </div>
  );
}

export default App;
