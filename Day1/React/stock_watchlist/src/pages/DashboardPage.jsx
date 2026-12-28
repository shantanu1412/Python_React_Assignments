
import Card from "../components/Card";
import { calculateHoldings } from "../utils/holdings";
import style from "./DashboardPage.module.css";

function DashboardPage({ trades }) {

    const holdings = calculateHoldings(trades);

    const totalBuy = trades
        .filter((trade) => trade.side === "BUY")
        .reduce(
            (total, trade) => total + trade.quantity * trade.price,
            0
        );

    const totalSell = trades
        .filter((trade) => trade.side === "SELL")
        .reduce(
            (total, trade) => total + trade.quantity * trade.price,
            0
        );

    return (
        <div className={style.dashboard_page}>

            <h2>Dashboard</h2>

            {/* Summary Cards */}
            <div className={style.dashboard_summary}>

                <Card title="Symbols Held">
                    <h2>{holdings.length}</h2>
                </Card>

                <Card title="Total BUY Value">
                    <h2>₹{totalBuy.toFixed(2)}</h2>
                </Card>

                <Card title="Total SELL Value">
                    <h2>₹{totalSell.toFixed(2)}</h2>
                </Card>

            </div>

            {/* Holdings Table */}
            <Card title="My Holdings">

                {holdings.length === 0 ? (
                    <p>No holdings available.</p>
                ) : (

                    <table>
                        <thead>
                            <tr>
                                <th>Symbol</th>
                                <th>Net Quantity</th>
                                <th>Average Buy Price</th>
                            </tr>
                        </thead>

                        <tbody>
                            {holdings.map((holding) => (
                                <tr key={holding.symbol}>
                                    <td>{holding.symbol}</td>
                                    <td>{holding.netQuantity}</td>
                                    <td>
                                        ₹{holding.averageBuyPrice.toFixed(2)}
                                    </td>
                                </tr>
                            ))}
                        </tbody>
                    </table>

                )}

            </Card>

        </div>
    );
}

export default DashboardPage;
