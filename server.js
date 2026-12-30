const express = require('express');
const path = require('path');
const contact = require('./src/server/contact');

const app = express();
const port = process.env.PORT || 3000;

app.set('trust proxy', true);
app.use('/api/contact', contact);
app.use('/api/test-email', require('./src/server/test-email'));
app.use('/api/debug', require('./src/server/debug')); // TEMPORARY: remove after email is fixed

app.use(express.static(path.join(__dirname, 'public')));
app.get('*', (req, res) => {
  res.sendFile(path.join(__dirname, 'public', 'index.html'));
});
app.listen(port, () => console.log(`cervia.site.listening port=${port}`));
