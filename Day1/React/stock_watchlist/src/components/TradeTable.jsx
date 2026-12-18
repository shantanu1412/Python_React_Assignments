import style from "./TradeTable.module.css";

function TradeTable({ trades, searchText, onDeleteTrade }) {

    if (trades.length === 0) {
        return <p>No trades found</p>;
    }

    function highlightSymbol(symbol) {
        if (!searchText) return symbol;

        const index = symbol
            .toLowerCase()
            .indexOf(searchText.toLowerCase());

        if (index === -1) return symbol;

        const before = symbol.slice(0, index);
        const match = symbol.slice(index, index + searchText.length);
        const after = symbol.slice(index + searchText.length);

        return (
            <>
                {before}
                <mark>{match}</mark>
                {after}
            </>
        );
    }

    return (
        <table className={style.trade_table}>
            <thead>
                <tr>
                    <th>Date</th>
                    <th>Symbol</th>
                    <th>Side</th>
                    <th>Quantity</th>
                    <th>Price</th>
                    <th>Trade Value</th>
                    <th>Action</th>
                </tr>
            </thead>

            <tbody>
                {trades.map((trade) => (
                    <tr key={trade.id}>
                        <td>{trade.date}</td>

                        <td>{highlightSymbol(trade.symbol)}</td>

                        <td className={
                            trade.side === "BUY" ? style.buy : style.sell
                        }>
                            {trade.side}
                        </td>

                        <td>{trade.quantity}</td>
                        <td>₹{trade.price}</td>
                        <td>₹{trade.quantity * trade.price}</td>

                        <td>
                            <button
                                onClick={() => onDeleteTrade(trade.id)}
                            >
                                Delete
                            </button>
                        </td>
                    </tr>
                ))}
            </tbody>
        </table>
    );
}

export default TradeTable;