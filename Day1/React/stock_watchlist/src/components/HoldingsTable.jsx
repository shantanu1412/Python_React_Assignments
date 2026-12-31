import style from "./HoldingsTable.module.css";
function HoldingsTable({ holdings }) {

    if (!holdings || holdings.length === 0) {
        return <p>No data available</p>;
    }

    const totalMarketValue = holdings.reduce(
        (total, stock) => total + Number(stock.market_value),
        0
    );

    const totalPnl = holdings.reduce(
        (total, stock) => total + Number(stock.unrealised_pnl),
        0
    );

    return (
       <div className={style.tableContainer}>
        <table className={style.table}>
            <thead>
                <tr>
                    <th>Symbol</th>
                    <th>Net Quantity</th>
                    <th>Average Buy Price</th>
                    <th>Current Price</th>
                    <th>Market Value</th>
                    <th>Unrealised P&L</th>
                    <th>P&L %</th>
                </tr>
            </thead>

            <tbody>
                {holdings.map((stock) => (
                    <tr key={stock.symbol}>
                        <td>{stock.symbol}</td>
                        <td>{stock.net_qty}</td>
                        <td>{Number(stock.avg_buy_price).toFixed(2)}</td>
                        <td>{Number(stock.current_price).toFixed(2)}</td>
                        <td>{Number(stock.market_value).toFixed(2)}</td>

                        <td style={{
                            color: stock.unrealised_pnl >= 0 ? "green" : "red"
                        }}>
                            {Number(stock.unrealised_pnl).toFixed(2)}
                        </td>

                        <td style={{
                            color: stock.pnl_pct >= 0 ? "green" : "red"
                        }}>
                            {Number(stock.pnl_pct).toFixed(2)}%
                        </td>
                    </tr>
                ))}
            </tbody>

            <tfoot>
                <tr>
                    <th colSpan="4">Total</th>
                    <th>{totalMarketValue.toFixed(2)}</th>
                    <th>{totalPnl.toFixed(2)}</th>
                    <th>-</th>
                </tr>
            </tfoot>
        </table>
        </div>
    );
}

export default HoldingsTable;
