
movies = [{
    'movie_name':'Salaar',
    'shows':{
        '12:30PM':{
            'available_seats':['a1','a2','a3','a3']
        },
        '5:30PM':{
            'available_seats':['a1','a2','a3','a3']
        }
    } 
},
{
    'movie_name':'Leader',
    'shows':{
        '12:30PM':{
            'available_seats':['a1','a2','a3','a3']
        },
        '5:30PM':{
            'available_seats':['a1','a2','a3','a3']
        },
        '9:00PM':{
            'available_seats':['a1','a2','a3','a3']
        }
    } 
}
]
booked_tickets = []
booking_details={}
shows = ['12:30PM','5:00PM','9:00PM']
#generic functions
def render_options(options):
    for option in options:
        print(option)
    return input('Select an Option: ')

def membership_check(movie):
    for each in movies:
        if each.get('movie_name')==movie:
            return True
    return False


#user functions
def view_movies():
    print('-'*100)
    print('List Of Movies: ')
    print('-'*50)
    for movie in movies:
        movie_name = movie.get('movie_name')
        shows = movie.get('shows')
        tickets = 0
        for show in shows.values():
            #print(show['available_seats'])
            tickets += len(show.get('available_seats'))
        print('Movie Name: ',movie_name)
        print('Available Tickets: ',tickets)
        print('-'*50)
    print('-'*100)

def view_show_timings():
    print('-'*100)
    print('List Of Shows: ')
    # lst_show = set()
    # for movie in movies:
    #     shows = movie.get('shows')
    #     for show in shows:
    #         lst_show.add(show)
    # for show in lst_show:
    #     print(show)
    for show in shows:
        print(show)
    print('-'*100)

#admin functions
def add_movie():
    movie = input('Enter movie name: ')
    is_there = membership_check(movie)
    if not is_there:
        show_time = int(input('How many show per day(1 to 3): '))
        no_of_seats = int(input('Enter number of seats:1 to 10 '))
        if (show_time>0 and show_time<4) and (no_of_seats>0 and no_of_seats<=10):
            
            add_seats=[]
            seat_type=65#for seat name(ABCD like that)
            v1=1
            for i in range(1,no_of_seats+1):
                seat = chr(seat_type) + str(i)
                if v1>5:
                    seat_type+=1#incresing the seat name to a to b to c like that
                    v1=1#every five seats changing the rowname like(a,b,c)
                add_seats.append(seat)
                v1+=1
            list_shows={}
            for i in range(show_time):
                list_shows.update({shows[i]:{'available_seats':add_seats}})

            new_movie = {'movie_name':movie,'shows':list_shows}
            movies.append(new_movie)
            print('>'*15,'movie added')
            print(movies)
            return
        else:
            print('enter proper show time or seats!')
            add_movie()
    else:
        print('>'*15,'movie already there')
        add_movie()

def add_shows():
    pass

def manage_seats():
    pass

def delete_movie_show():
    pass

def view_bookings():
    pass

def delete_movie(movie):
    if membership_check(movie):
        print('>'*15,'movie deleted')
    else:
        print('>'*15,'movie is not there.')


def admin():
    options = ['1.Add Movies','2.Add Shows', '3.Manage Seats','4.Delete Movies/Shows','5.View Bookings','6.Exit']
    option = render_options(options)
    if option  == '1':
        add_movie()
    elif option  == '2':
        add_shows()
    if option  == '3':
        manage_seats()
    elif option  == '4':
        delete_movie_show()
    elif option  == '5':
        view_bookings()
    elif option  == '6':
        print('>'*15,'Exitting....')
        return
    admin()
def user():
    options = ['1.view movies','2.view show timings','3.select seats','4.book tickets','5.view booking details','6.Exit']
    option = render_options(options)
    if option  == '1':
        view_movies()
    elif option  == '2':
        view_show_timings()
    if option  == '3':
        pass
    elif option  == '4':
        pass
    elif option  == '5':
        pass
    elif option  == '6':
        print('>'*15,'Exitting...')
        return
    user()
def main():
    options = ['1.Admin','2.User','3.Exit']
    option = render_options(options)
    if option  == '1':
        admin()
    elif option  == '2':
        user()
    elif option  == '3':
        print('>'*15,'Exit')
        return
    else:
        print('*'*50,'wrong Input','*50')
    main()



if __name__ == '__main__':
    main()