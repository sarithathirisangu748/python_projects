def find_winner(bidder_detail):
    highest_bid=0
    winner=""
    for bidder in bidder_detail:
        bidding_price=bidder_detail[bidder]
        if bidding_price>highest_bid:
            highest_bid=bidding_price
            winner=bidder
    print(f"Winner of the auction is {winner}!!!")
    
bidder_data={}
end_bidder_data=False
while not end_bidder_data:
    name=input("Enter the name of the bitter:")
    amount=int(input("Enter the bitting amount:"))
    bidder_data[name]=amount
    extra_bidders=input("Is there any other bitters present(yes/no)").lower()
    if extra_bidders=='no':
        end_bidder_data=True
        find_winner(bidder_data)