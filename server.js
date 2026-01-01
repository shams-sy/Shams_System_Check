const express = require('express');
const { spawn } = require('child_process');
const path = require('path');
const app = express();
const port = 3000;

// Serve static files from the 'public' directory
app.use(express.static('public'));

// Route for the main page
app.get('/', (req, res) => {
    res.sendFile(path.join(__dirname, 'public', 'index.html'));
});

// API endpoint to get disk space information
app.get('/api/disk-space', (req, res) => {
    const pythonProcess = spawn('python', ['disk_space.py']);

    let data = '';
    pythonProcess.stdout.on('data', (chunk) => {
        data += chunk;
    });

    pythonProcess.stderr.on('data', (error) => {
        console.error(`Python script error: ${error}`);
        res.status(500).json({ error: `Python script error: ${error}` });
    });

    pythonProcess.on('close', (code) => {
        if (code === 0) {
            try {
                const result = JSON.parse(data);
                res.json(result);
            } catch (parseError) {
                res.status(500).json({ error: `Failed to parse Python output: ${parseError}` });
            }
        } else {
            res.status(500).json({ error: `Python script exited with code: ${code}` });
        }
    });
});

app.listen(port, () => {
    console.log(`Shams_System_Check server running at http://localhost:${port}`);
});