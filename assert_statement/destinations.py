"""
 An assert statement can be used to test that a condition is met.
If the condition evaluates to False, an AssertionError is raised with an optional error message.
"""

"""
an assert statement that checks if destination is in the destinations keys.
If it isn’t, the AssertionError message should read, 'Sorry, Small World currently does not fly to this destination!'
"""

destinations = {
  'BUD': 'Budapest',
  'CMN': 'Casablanca',
  'IST': 'Istanbul'
}
print('Welcome to Small World Airlines!')
print('What is the airport code of your travel destination?')
destination = 'HYD' #

# Checkpoint 2
assert destination in destinations, 'Sorry, Small World currently does not fly to this destination!'

# Checkpoint 1
city_name = destinations[destination]
print('Great! Retrieving information for your flight to ...' + city_name)
