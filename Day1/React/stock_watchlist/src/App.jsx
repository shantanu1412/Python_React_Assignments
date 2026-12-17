import Headder from './components/Headder';
import Stock_card from './components/Stock_card';
import Footer from './components/Footer';
import Summary_card from './components/Summary_card'
//import {stocks} from './data/stocks';
import Holding_stocks from './components/Holdings_table'
import QuantityInput from './components/quantityInput';
import Counter from "./components/counter";
import SideToggle from "./components/sideToggle";
import TradeForm from "./components/TradeForm";
import { useState } from "react";
import { stocks as initialStocks } from "./data/stocks";
import AddStock from "./components/AddStocks";

import './App.css';

function App(){

  // const stocks = [
  //   { symbol: 'Thinqloud', name: 'Thinqloud Solutions', price: 150.25, change: 1.5 },
  //   { symbol: 'GOOGL', name: 'Alphabet Inc.', price: 2800.75, change: -0.8 },
  //   { symbol: 'AMZN', name: 'Amazon.com Inc.', price: 3500.10, change: -1.3 },
  //   { symbol: 'TCS', name: 'Tata Consultancy Services', price: 300.50, change: 1.2 },
  // ];
  const [stocks, setStocks] = useState(initialStocks);
  const [filter, setFilter] = useState("ALL");
  const [searchTerm, setSearchTerm] = useState("");

  function handleAddStock(newStock) {
    if (!newStock.symbol) {
        alert("Symbol cannot be empty");
        return;
    }

    const alreadyExists = stocks.some(
        (stock) => stock.symbol.toUpperCase() === newStock.symbol
    );

    if (alreadyExists) {
        alert("Stock already exists");
        return;
    }

    setStocks([...stocks, newStock]);
}

function handleRemoveStock(id) {
    const updatedStocks = stocks.filter(
        (stock) => stock.id !== id
    );

    setStocks(updatedStocks);
}
const filteredByType = stocks.filter((stock) => {
    if (filter === "GAINERS") {
        return stock.change > 0;
    }

    if (filter === "LOSERS") {
        return stock.change < 0;
    }

    return true;
});

const filteredStocks = filteredByType.filter((stock) => {
    return (
        stock.symbol.toLowerCase().includes(searchTerm.toLowerCase()) ||
        stock.name.toLowerCase().includes(searchTerm.toLowerCase())
    );
});



  return(
    <div className = "app">
      <Headder />

      <p className = "count">
        {stocks.length} Stocks Watching</p>

    <div className="filters">
      <button onClick={() => setFilter("ALL")}>All</button>
      <button onClick={() => setFilter("GAINERS")}>Gainers</button>
      <button onClick={() => setFilter("LOSERS")}>Losers</button>
    </div>

    <input
      className="search-input"
      type="text"
      placeholder="Search stock..."
      value={searchTerm}
      onChange={(event) => setSearchTerm(event.target.value)}
      />

     <p>
    Showing {filteredStocks.length} of {stocks.length} stocks
    </p>


      <div className = "stock-container"></div>
        
          <Stock_card
             stocks={filteredStocks}
         onRemoveStock={handleRemoveStock} 
          />
        
      

      
      <section className="Summary_cardSection">
        <Summary_card stocks={stocks} />  
      </section>
      
       <section className="holdings_section">
                <Holding_stocks />
       </section>

       <Counter />

       <SideToggle />

       <QuantityInput />
       <TradeForm/>
       <AddStock onAddStock={handleAddStock} />
       <section> <Footer />  </section>
      
      </div>
   
  );

}

export default App;
