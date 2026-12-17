

export function getGainers(stocks){
    return (

        stocks.filter((stock)=>{
            return stock.change> 0;

        })

    );

}

export function getLosers(stocks){
    return (
        stocks.filter((stock)=>{
            return stock.change < 0;

        })

    );
    
}

export function averagePrice(stocks){
    

        const avgPrice = (total , stocks)=>{
            return total + stocks.price ;
        };

        const totalprice = stocks.reduce(avgPrice,0);

        return totalprice / stocks.length;
  

    
    
}

export function highestPrice(stocks){

     const highPrice = (high , stocks)=>{
              if( stocks.price > high) {
                return stocks.price ;
            }

            return high;
        };
    
    const highprice = stocks.reduce(highPrice,0)
        
    return highprice

    
}

