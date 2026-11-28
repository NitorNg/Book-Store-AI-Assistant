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
    <div>
        <form onSubmit={handleRegister} id="register">
            <label htmlFor="username">Username:</label>
            <input
            value={username}
            className='border'
            id="username"
            type='text'
            onChange={(e) => setUserName(e.target.value)}
            placeholder="John"
            ></input>

            <label htmlFor="email">Email:</label>
            <input
            value={email}
            className='border'
            id="email"
            type="email"
            onChange={(e) => setEmail(e.target.value)}
            placeholder="John@gmail.com"
            ></input>

            <label htmlFor="password">Password:</label>
            <input
            value={password}
            className='border'
            id="password"
            type="password"
            minLength={7}
            onChange={(e) => setPassword(e.target.value)}
            placeholder="12345"
            ></input>
        </form>

        <button form="register" className='border' type="submit"> Register</button>
    </div>
  )
}

export default Register