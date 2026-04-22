const API_BASE = '/api';

async function drawFortune() {
    try {
        const response = await fetch(`${API_BASE}/draw`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        });
        
        if (!response.ok) {
            throw new Error('Network response was not ok');
        }
        
        return await response.json();
    } catch (error) {
        console.error('Error drawing fortune:', error);
        throw error;
    }
}

async function getHistory() {
    try {
        const response = await fetch(`${API_BASE}/history`);
        
        if (!response.ok) {
            throw new Error('Network response was not ok');
        }
        
        return await response.json();
    } catch (error) {
        console.error('Error fetching history:', error);
        throw error;
    }
}
