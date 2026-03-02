import { Server } from "socket.io";
import { scores } from "./store";

export function initSocket(server: any) {
  const io = new Server(server, {
    cors: { origin: "*" }
  });

  io.on("connection", (socket) => {
    console.log("Client connected");

    socket.emit("leaderboard", scores);

    socket.on("score", (data) => {
      scores.push(data);
      scores.sort((a, b) => b.score - a.score);
      io.emit("leaderboard", scores.slice(0, 10));
    });
  });
}
