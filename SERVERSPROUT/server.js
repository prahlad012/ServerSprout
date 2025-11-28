const express = require('express');
const app = express();
const PORT = process.env.PORT || 3000;

// Simple homepage route
app.get('/', (req, res) => {
  res.send('Welcome to ServerSprout Node.js backend');
});

// Add more API or panel routes here

app.listen(PORT, () => {
  console.log(`ServerSprout Node server running on port ${PORT}`);
});
