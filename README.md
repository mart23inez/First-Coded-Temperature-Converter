# First-Coded-Temperature-Converter
My own temperature converter. The idea came from Bro Code's YouTube Tutorial but I coded it all myself.
# Temperature-Converter
A command-line temperature converter that converts between Celsius, Fahrenheit,
and Kelvin, with input validation so it won't crash on bad input and an option
to convert another temperature without restarting.

**To run:** `python temperature_converter.py`

## Features I built in
- Input validation using try/except so non-numeric temperatures don't crash it
- Nested loops — smaller input loops inside one big loop that lets the user convert again
- Flags to remember a loop's result and control the outer loop after breaking out
- Re-prompting on invalid input at every prompt (degrees, unit, confirmation, restart)
- All three conversion directions (C, F, K) with a confirmation and restart cycle

## Notes
This project took me 8 hours (two 4hr sessions) to complete within the day. 
This is my own creation without the use of anybodys code as an outline.
I will say, however, that the idea did come from Bro Code's YouTube Tutorial.
New stuff:
Nested Loops: I was able to create a loop inside a loop for things like confirming
that the user entered the proper input. All of that is inside the bigger loop 
which asks the user at the end if they would like to convert another temperature.
Flags: This one was trickier than the nested loops imo. Creating a variable
before the inner loop so that once the inner loop breaks, the program
remembers what the result was from said loop. This result would then 
continue the program or do what the respected action calls for (if that makes sense).
Input Validation with re-prompting: I've done this one before in my previous projects
(Calculator and Weight Converter) but it was more of a hassle to do here since I had
to apply it with the Nested Loops. This project is the most complex and difficult one
that I've made yet but it also is the one I enjoyed the most. With the help of some
online forums and AI (Claude), I was able to understand completely all of this. 
This will also be the last project I make until I learn functions because the 
there's a lot of repeated code that violates DRY.

I used AI (Claude) as a tutor and some online forums to help me understand new
concepts like nested loops and flags, but I wrote and debugged the code myself.

Today is July 10th, 2026. I plan on becoming a Software Developer or working in
Cybersecurity. — Martinez
