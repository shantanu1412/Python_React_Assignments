function SummaryBar({ count, totalBuy, totalSell, netValue }) {
    return (
        <div className="summary_bar">

            <div>
                <h3>Total Trades</h3>
                <p>{count}</p>
            </div>

            <div>
                <h3>BUY Value</h3>
                <p>₹{totalBuy.toFixed(2)}</p>
            </div>

            <div>
                <h3>SELL Value</h3>
                <p>₹{totalSell.toFixed(2)}</p>
            </div>

            <div>
                <h3>Net Value</h3>
                <p>₹{netValue.toFixed(2)}</p>
            </div>

        </div>
    );
}

export default SummaryBar;