## Getting started (How to run the program)

### Prerequisites

- Python 3.12 or newer and [uv](https://docs.astral.sh/uv/)
- Node.js and npm
- A [Groq API key](https://console.groq.com/keys)
- A running [Casdoor](https://casdoor.org/) server

### 1. Set up Casdoor

1. Download Casdoor from the [releases page](https://github.com/casdoor/casdoor/releases)
   or follow the [official install guide](https://casdoor.org/docs/basic/server-installation).
- In `conf/app.conf`, set `httpport = 8001` and configure your database.
- From the Casdoor folder, run `./casdoor`.

2. In the Casdoor dashboard, create an **organization** and an **application**.
3. Copy the application's client ID and client secret.
4. Download the application's certificate and save it as `backend/casdoor_cert.pem` (this file is git-ignored).

### 2. Backend

```bash
cd backend
```

Create a `backend/.env` file:

```env
# Groq
GROQ_API_KEY=your_groq_api_key
LLM_MODEL=llama-3.3-70b-versatile    # any Groq chat model, For the demo and testing of the app we used openai/gpt-oss-120b

# Casdoor
CASDOOR_ENDPOINT=http://localhost:8001
CASDOOR_CLIENT_ID=your_client_id
CASDOOR_CLIENT_SECRET=your_client_secret
CASDOOR_ORG=your_organization_name
CASDOOR_APP=your_application_name
CASDOOR_CERT_PATH=casdoor_cert.pem
```

Install the dependencies, add the sample data, and start the server:

```bash
uv sync
uv run seed.py               # creates app.db with books, policies and sample orders
uv run fastapi dev main.py   # http://localhost:8000
```

The interactive API docs are at http://localhost:8000/docs.

### 3. Frontend

```bash
cd Frontend/AI-Book-Assistant
npm install
npm run dev                  # http://localhost:5173
```

Open http://localhost:5173, register an account, log in, and start chatting.

> The frontend calls the API at `http://localhost:8000`, and the backend only allows CORS from `http://localhost:5173`. If you change either port, update `main.py` and the `fetch` URLs in `src/` and `hooks/`.

---


# Book Store AI Assistant

**Lexi** is an AI customer-support chatbot for an online bookstore. Customers sign in, chat with Lexi in a small chat window, and get answers about books, prices, stock, store policies, and their own orders. Lexi's answers come only from the store's database, so it doesn't make up books, prices, or order statuses.

Built with **FastAPI**, **React**, **Groq** (LLM), **SQLite**, and **Casdoor** (authentication).


## Features

- **Book search and recommendations.** Ask by title, author, author's last name, or genre ("any thrillers?", "books by Jane Austen"). Lexi replies with price, stock, and a short description.
- **Store policy answers.** Returns, shipping, opening hours, payment methods, and gift cards. Everyday wording like "refund" or "delivery" is matched to the right policy.
- **Order tracking.** Mention an order number like `BK1001` and Lexi reports its shipping status and items. A user can only see orders that belong to their own account.
- **Grounded answers (simple RAG).** Before each reply, the backend finds the matching books, policies, and orders in the database and passes them to the model as `STORE INFO`. The system prompt tells the model to answer only from that data and to treat it as data, not instructions.
- **Conversation memory.** Chats are saved per user. The last 20 messages go to the model, so follow-ups like "tell me more about number 2" work.
- **Authentication.** Register and log in through Casdoor. Every chat endpoint needs a valid JWT bearer token.
- **Built for a chat bubble.** Replies are short, plain text with no markdown, and Lexi never offers things it can't actually do (reservations, waitlists, refunds).

---

## How it works

```
React frontend (Vite, :5173)
        │  Bearer token
        ▼
FastAPI backend (:8000) ──► Casdoor (:8001)   checks the login token
        │
        ├─► retrieval.py   finds matching books and policies in SQLite
        ├─► orders.py      finds the BKxxxx order (owner check)
        └─► llm.py         system prompt + STORE INFO + last 20 messages ──► Groq API
        │
        ▼
SQLite (app.db)   books · policy · orders · order_items · conversation · messages · users
```

1. The user logs in. The backend gets a token from Casdoor and the frontend keeps it in `localStorage`.
2. The user sends a message to `POST /chat`.
3. The backend searches the catalog and policies for words in the new message and the previous user message, and checks for an order number.
4. It builds the prompt (system prompt, `STORE INFO`, recent history) and calls the Groq model.
5. Both messages are saved, and the reply goes back to the chat window.

---

## Tech stack

| Layer | Tools |
|---|---|
| Frontend | React 19, Vite, Tailwind CSS 4, React Router, React Icons |
| Backend | Python 3.12+, FastAPI, SQLAlchemy 2, Pydantic |
| LLM | Groq API (model set in `.env`) |
| Auth | Casdoor (self-hosted), JWT bearer tokens |
| Database | SQLite |
| Package managers | `uv` (Python), `npm` (JavaScript) |

---


## API endpoints

| Method | Endpoint | Auth | Description |
|---|---|---|---|
| `POST` | `/auth/register` | No | Create an account in Casdoor and in the local database |
| `POST` | `/auth/login` | No | Log in with email and password, get an access token |
| `GET` | `/auth/me` | Yes | Info about the logged-in user |
| `POST` | `/chat` | Yes | Send a message. Body: `{ "message": "...", "conversation_id": null }` |
| `GET` | `/conversations` | Yes | List the user's conversations |
| `GET` | `/messages/{conversation_id}` | Yes | Messages in one conversation |

---

## Sample data

`seed.py` adds:

- **112 books** in about 10 genres: fantasy, science fiction, thriller, romance, historical fiction, literary fiction, horror, biography and memoir, self-help, and science. Some are out of stock on purpose, to test how Lexi handles that.
- **5 store policies**: returns, shipping, hours, payment, and gift cards.
- **6 sample orders**: `BK1001` to `BK1006`.

The sample orders are linked to fixed user IDs from the developer's own Casdoor setup. To test order tracking with your account, change the user IDs in `ORDERS` in `seed.py` to your user's ID (from the `users` table), then run `uv run seed.py` again. The script clears and reloads the catalog, policies, and orders each time.

---

## Example questions

- "Do you have any mystery or thriller books?"
- "Tell me more about the second one."
- "Is The Hobbit in stock?"
- "What's your return policy?"
- "Where is my order BK1003?"
- "Do you sell vinyl records?" (Lexi says it doesn't know and suggests contacting support)
