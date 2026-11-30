import Headder from './components/Headder';
import Stock_card from './components/Stock_card';
import Footer from './components/Footer';

import './App.css';

function App(){

  const stocks = [
    { symbol: 'Thinqloud', name: 'Thinqloud Solutions', price: 150.25, change: 1.5 },
    { symbol: 'GOOGL', name: 'Alphabet Inc.', price: 2800.75, change: -0.8 },
    { symbol: 'AMZN', name: 'Amazon.com Inc.', price: 3500.10, change: -1.3 },
    { symbol: 'TCS', name: 'Tata Consultancy Services', price: 300.50, change: 1.2 },
  ];

  return(
    <div className = "app">
      <Headder />

      <p className = "count">
        {stocks.length} Stocks Watching</p>


      <div className = "stock-container">
        {stocks.map((stock) => (
          <Stock_card
            key={stock.symbol}
            symbol={stock.symbol}
            name={stock.name}
            price={stock.price}
            change={stock.change}
          />
        ))}
      </div>
      <Footer />  
      </div>
   
  );

}

export default App;
