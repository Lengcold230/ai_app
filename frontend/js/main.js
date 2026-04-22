document.addEventListener('DOMContentLoaded', () => {
    // State
    let coinInserted = false;
    let isDrawing = false;

    // DOM Elements
    const coin = document.getElementById('coin');
    const omikujiBox = document.getElementById('omikuji-box');
    const instruction = document.getElementById('instruction');
    const stick = document.getElementById('stick');
    
    // Modal Elements
    const resultModal = document.getElementById('result-modal');
    const closeResultBtn = document.getElementById('close-result');
    const resultTitle = document.getElementById('result-title');
    const resultPoem = document.getElementById('result-poem');
    const resultDetails = document.getElementById('result-details');
    
    // History Elements
    const historyBtn = document.getElementById('history-btn');
    const closeHistoryBtn = document.getElementById('close-history');
    const historySidebar = document.getElementById('history-sidebar');
    const historyList = document.getElementById('history-list');
    const overlay = document.getElementById('sidebar-overlay');

    // --- Interaction Logic ---

    // Coin Click -> Insert
    coin.addEventListener('click', () => {
        if (coinInserted || isDrawing) return;

        // Play animation
        coin.classList.add('coin-dropping');
        
        setTimeout(() => {
            coinInserted = true;
            coin.style.display = 'none'; // hide coin
            
            // Unlock box
            omikujiBox.classList.remove('locked');
            omikujiBox.classList.add('unlocked');
            instruction.textContent = "點擊或搖晃籤筒來求籤！";
        }, 600); // match animation duration
    });

    // Box Click -> Draw
    omikujiBox.addEventListener('click', async () => {
        if (!coinInserted || isDrawing) return;
        
        isDrawing = true;
        instruction.textContent = "正在為您求籤...";
        
        // Shake animation
        omikujiBox.classList.add('shaking');

        try {
            // Call API
            const result = await drawFortune();
            
            // Wait a bit for dramatic effect
            setTimeout(() => {
                omikujiBox.classList.remove('shaking');
                stick.classList.add('stick-out');
                
                setTimeout(() => {
                    showResult(result);
                    resetState();
                }, 800); // Wait for stick animation
                
            }, 1000);
            
        } catch (error) {
            alert('求籤時發生錯誤，請稍後再試。');
            resetState();
        }
    });

    function showResult(data) {
        resultTitle.textContent = data.result;
        resultPoem.textContent = data.poem;
        
        // Parse details
        const details = JSON.parse(data.details);
        resultDetails.innerHTML = '';
        for (const [key, value] of Object.entries(details)) {
            const detailDiv = document.createElement('div');
            detailDiv.className = 'detail-item';
            detailDiv.innerHTML = `<strong>${key}</strong> <span>${value}</span>`;
            resultDetails.appendChild(detailDiv);
        }
        
        resultModal.showModal();
    }

    function resetState() {
        coinInserted = false;
        isDrawing = false;
        stick.classList.remove('stick-out');
        omikujiBox.classList.remove('unlocked');
        omikujiBox.classList.add('locked');
        
        coin.classList.remove('coin-dropping');
        coin.style.display = 'flex';
        instruction.textContent = "點擊硬幣投入 100 日圓以解鎖求籤";
    }

    closeResultBtn.addEventListener('click', () => {
        resultModal.close();
    });

    // --- History Logic ---

    historyBtn.addEventListener('click', async () => {
        openSidebar();
        await loadHistory();
    });

    closeHistoryBtn.addEventListener('click', closeSidebar);
    overlay.addEventListener('click', closeSidebar);

    function openSidebar() {
        historySidebar.classList.add('open');
        overlay.classList.add('show');
    }

    function closeSidebar() {
        historySidebar.classList.remove('open');
        overlay.classList.remove('show');
    }

    async function loadHistory() {
        try {
            const records = await getHistory();
            renderHistory(records);
        } catch (error) {
            historyList.innerHTML = '<p class="empty-msg">無法載入紀錄。</p>';
        }
    }

    function renderHistory(records) {
        if (!records || records.length === 0) {
            historyList.innerHTML = '<p class="empty-msg">尚無求籤紀錄，投入 100 日圓來求取你的第一支籤吧！</p>';
            return;
        }

        historyList.innerHTML = '';
        records.forEach(record => {
            const date = new Date(record.created_at).toLocaleString('zh-TW');
            
            const item = document.createElement('div');
            item.className = 'history-item';
            item.innerHTML = `
                <div class="history-item-header">
                    <span class="history-item-result">${record.result}</span>
                    <span class="history-item-date">${date}</span>
                </div>
                <p class="history-item-poem">${record.poem}</p>
            `;
            historyList.appendChild(item);
        });
    }
});
