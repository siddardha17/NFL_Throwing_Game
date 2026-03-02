import express from "express";
import http from "http";
import cors from "cors";
import { initSocket } from "./socket";

const app = express();

// Middlewares
app.use(cors());
app.use(express.json());

// Create HTTP server
const server = http.createServer(app);

// Initialize Socket.IO
initSocket(server);

// Start server
server.listen(3000, () => {
  console.log("Backend running on http://localhost:3000");
});
