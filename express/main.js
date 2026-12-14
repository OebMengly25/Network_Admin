const exprss = require('express');
const app = exprss();
const port = 3000;

app.get('/', (req, res) => {
    res.send('Hello Mengly!');
});
app.listen(port, () => {
    console.log(`Example app listening on port ${port}`);
});