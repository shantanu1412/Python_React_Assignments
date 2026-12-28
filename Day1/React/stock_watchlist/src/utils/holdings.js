
export function calculateHoldings(trades) {

    const holdingsMap = {};

    trades.forEach((trade) => {

        const { symbol, side, quantity, price } = trade;

        if (!holdingsMap[symbol]) {
            holdingsMap[symbol] = {
                symbol,
                netQuantity: 0,
                totalBuyQuantity: 0,
                totalBuyValue: 0
            };
        }

        if (side === "BUY") {
            holdingsMap[symbol].netQuantity += quantity;
            holdingsMap[symbol].totalBuyQuantity += quantity;
            holdingsMap[symbol].totalBuyValue += quantity * price;
        }

        if (side === "SELL") {
            holdingsMap[symbol].netQuantity -= quantity;
        }

    });

    return Object.values(holdingsMap)
        .filter((holding) => holding.netQuantity !== 0)
        .map((holding) => ({
            symbol: holding.symbol,
            netQuantity: holding.netQuantity,
            averageBuyPrice: holding.totalBuyQuantity > 0
                ? holding.totalBuyValue / holding.totalBuyQuantity
                : 0
        }));
}
