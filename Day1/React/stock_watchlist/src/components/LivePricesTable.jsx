import style from "./LivePricesTable.module.css";
import { useState, useEffect } from "react";

function LivePricesTable({ holdings, prices }) {
    const [priceChanges, setPriceChanges] = useState({});

  
useEffect(() => {
    const timers = [];

    setPriceChanges((previousChanges) => {
        const updatedChanges = { ...previousChanges };

        prices.forEach((item) => {
            const oldPrice = updatedChanges[item.symbol]?.price;
            const newPrice = Number(item.current_price);

            if (oldPrice !== undefined && oldPrice !== newPrice) {
                updatedChanges[item.symbol] = {
                    price: newPrice,
                    direction: newPrice > oldPrice ? "up" : "down"
                };

                const timer = setTimeout(() => {
                    setPriceChanges((current) => ({
                        ...current,
                        [item.symbol]: {
                            ...current[item.symbol],
                            direction: null
                        }
                    }));
                }, 2000);

                timers.push(timer);

            } else if (oldPrice === undefined) {
                updatedChanges[item.symbol] = {
                    price: newPrice,
                    direction: null
                };
            }
        });

        return updatedChanges;
    });

    return () => {
        timers.forEach((timer) => clearTimeout(timer));
    };

}, [prices]);


    if (!holdings || holdings.length === 0) {
        return <p>No holdings available.</p>;
    }

    return (
        <div style={{ overflowX: "auto" }}>
            <table className = {style.tableContainer }>
                <thead className = {style.table_thead }>
                    <tr>
                        <th>Symbol</th>
                        <th>Quantity</th>
                        <th>Average Buy Price</th>
                        <th>Current Price</th>
                        <th>Market Value</th>
                        <th>Unrealised P&L</th>
                        <th>P&L %</th>
                    </tr>
                </thead>

                <tbody>
                    {holdings.map((stock) => {

                        const latestPrice = prices.find(
                            (item) => item.symbol === stock.symbol
                        );

                        const currentPrice = Number(
                            latestPrice?.current_price
                        );

                        const quantity = Number(stock.net_qty);
                        const averagePrice = Number(stock.avg_buy_price);

                        const marketValue = quantity * currentPrice;

                        const pnl =
                            (currentPrice - averagePrice) * quantity;

                        const pnlPercentage =
                            averagePrice > 0
                                ? ((currentPrice - averagePrice) / averagePrice) * 100
                                : 0;

                        return (
                            <tr key={stock.symbol}>
                                <td>{stock.symbol}</td>
                                <td>{quantity}</td>
                                <td>{averagePrice.toFixed(2)}</td>

                                <td>
                                    {latestPrice ? (
                                        <>
                                            {currentPrice.toFixed(2)}

                                            {priceChanges[stock.symbol]?.direction === "up" && (
                                                <span style={{ color: "green" }}> ↑</span>
                                            )}

                                            {priceChanges[stock.symbol]?.direction === "down" && (
                                                <span style={{ color: "red" }}> ↓</span>
                                            )}
                                        </>
                                    ) : (
                                        "N/A"
                                    )}
                                </td>

                                <td>
                                    {latestPrice
                                        ? marketValue.toFixed(2)
                                        : "N/A"}
                                </td>

                                <td style={{
                                    color: pnl >= 0 ? "green" : "red"
                                }}>
                                    {latestPrice ? pnl.toFixed(2) : "N/A"}
                                </td>

                                <td style={{
                                    color: pnlPercentage >= 0 ? "green" : "red"
                                }}>
                                    {latestPrice
                                        ? `${pnlPercentage.toFixed(2)}%`
                                        : "N/A"}
                                </td>
                            </tr>
                        );
                    })}
                </tbody>
            </table>
        </div>
    );
}

export default LivePricesTable;
