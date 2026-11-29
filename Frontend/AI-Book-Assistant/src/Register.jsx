import {useState} from 'react'
import {useNavigate} from 'react-router'
function Register() {

    const [username, setUserName] = useState()
    const [email, setEmail] = useState()
    const [password, setPassword] = useState()
    const navigate = useNavigate()

    async function handleRegister(e) {
        e.preventDefault()

        try {
            const res = await fetch("http://localhost:8000/auth/register", {
                method: "POST",
                headers: {"Content-Type": "application/json"},
                body: JSON.stringify({
                    "username": username,
                    "email": email,
                    "password": password,
                })
            })
            
            const data = await res.json()

            if (!res.ok) throw new Error(`Unable to register ${res.status}`)
            console.log(data.message)
            alert(data.message)
            
            setUserName("")
            setEmail("")
            setPassword("")

            navigate("/login", {replace: true})

            
        } catch (error) {
            console.error(error)
            alert(error.message)
        }
    }
  return (
    <div className="flex flex-col justify-center items-center h-screen">
        <form onSubmit={handleRegister} id="register" className=" flex flex-col gap-4 shadow-lg w-100 h-150 bg-[#F7F8F4] px-6 pt-8 rounded-4xl">

            <h1 className="font-bold text-2xl self-center"> Welcome! </h1>  
            <h2 className="font-light">Register to create an account</h2>

            <label htmlFor="username">Username:</label>
            <input
            value={username}
            className="shadow-md rounded-3xl pl-5 py-4 bg-white"
            id="username"
            type='text'
            onChange={(e) => setUserName(e.target.value)}
            placeholder="John"
            ></input>

            <label htmlFor="email">Email:</label>
            <input
            value={email}
            className="shadow-md rounded-3xl pl-5 py-4 bg-white"
            id="email"
            type="email"
            onChange={(e) => setEmail(e.target.value)}
            placeholder="John@gmail.com"
            ></input>

            <label htmlFor="password">Password:</label>
            <input
            value={password}
            className="shadow-md rounded-3xl pl-5 py-4 bg-white"
            id="password"
            type="password"
            minLength={7}
            onChange={(e) => setPassword(e.target.value)}
            placeholder="12345"
            ></input> 

            <button form="register" className="border w-fit mx-auto text-white bg-[#2F5233] px-5 py-4 rounded-2xl" type="submit"> Register</button>

        </form>

    </div>
  )
}

export default Register