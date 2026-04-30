// Sunucuya bağlanma (Sunucu IP ve portunu doğru girin, örneğin: 'http://localhost:5000')
const socket = require("socket.io-client")("http://127.0.0.1")
//const socket = io('http://127.0.0.1:5000');

socket.on('connect_error', (err) => {
  console.log('Sunucuya bağlanıldı! ${err.message}');
});

socket.on('message', (data) => {
  console.log('Gelen mesaj:', data);
  const messagesDiv = document.getElementById('messages');
  const messageElem = document.createElement('p');
  messageElem.textContent = data;
  messagesDiv.appendChild(messageElem);
});

document.getElementById('sendBtn').addEventListener('click', () => {
  const message = document.getElementById('messageInput').value;
  if (message.trim() !== '') {
    socket.send(message);
    document.getElementById('messageInput').value = '';
  }
});
