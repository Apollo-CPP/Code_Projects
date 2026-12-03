import keyboard
from time import sleep

print(keyboard.all_modifiers) # Prints out every single modifier key but on every side
print(keyboard.sided_modifiers) # Prints out the common modifier keys that are usually on the left side

print(keyboard.is_modifier("alt")) # Takes in a string as a parameter (put in a string of a key like alt, shift, w, or any keys to check if they are modifiers or not)
print(keyboard.is_modifier("w")) # False, the w key is not a modifier key

print(keyboard.key_to_scan_codes("alt")) # Returns the scan code (a code that the computer corresponds to "that" key) of the passed key, some values can have more than one scan code
keyboard.send("windows") # Presses the passed in key for you
# keyboard.send() also has two more parameters which are do_press and do_release, which are both set to True by default, you can turn them off if you want to

# I had to restart my computer because I had it hold down the f1 key and something happened
# keyboard.press("alt+f4") # Can even be in combinations as well lol, nice trolling XD
keyboard.press("windows") # Continues to hold down the windows key even if the program ended lol
keyboard.release("windows") # Now releases the windows key

print(keyboard.is_pressed("alt")) # Returns if a boolean if a key is pressed or not

custom_message = input("What custom message do you want to call later?: ")

def call_this_later(message: str):
    print(message)

keyboard.call_later(call_this_later, args=(custom_message, ), delay=1.0) # Just calls a function later with a custom delay with the args being a tuple and delay defaulting to like 0.0001

def print_key_details(event: keyboard.KeyboardEvent):
    print(f"Pressed: {event.name}")
    print(f"Scan Code: {event.scan_code}")
    print(f"Pressed time at: {event.time}")

keyboard.hook(print_key_details) # Puts an event listener on all available keyboards, invoking a callback (your defined function) each time a key is pressed or released
sleep(0.5)

keyboard.unhook(print_key_details) # Unhooks the hook through a function
keyboard.unhook_all() # Unhooks every single hook that you created

def on_press(event: keyboard.KeyboardEvent):
    print("Key press detected!")
    print(f"Pressed: {event.name}")

def on_release(event: keyboard.KeyboardEvent):
    print("Key release detected!")
    print(f"Released: {event.name}")

keyboard.on_press(on_press) # When any key is pressed, it will call this function
keyboard.on_release(on_release) # When any key is released, it will call this function
sleep(0.5)

keyboard.unhook_all()

keyboard.block_key("a") # Supresses the key events of the given key regardless of modifiers
keyboard.remap_key("c", "b") # When you press c, it types out b, great for trolling lol

meme = keyboard.parse_hotkey_combinations("alt+f4") # Parses (kinda like breaks down) the passed keys, modifiers, or actions into scan codes and structures them
print(meme)

keyboard.unhook_all()

def on_hotkey():
    print("Specified hotkeys have been pressed!")

keyboard.add_hotkey("ctrl+shift+a", on_hotkey) # Call this function whenever a combination of keys or hotkey has been pressed
sleep(1)

keyboard.remove_hotkey(on_hotkey) # Removes a hotkey through a function
keyboard.remove_all_hotkeys() # Removes all hotkeys

keyboard.remap_hotkey("alt+w", "ctrl+f") # When the combination in the first parameter is pressed, it gets suppressed and the combination in the second parameter is executed instead

# Stores the currently pressed keys and their scan codes in a list then releases them
current_state = keyboard.stash_state()
print(current_state)

# Releases any other key that is currently being pressed and presses the keys that correspond to the scan code inside of the list
sleep(2)
keyboard.restore_state(current_state)

# Does the same thing but for modifiers
# keyboard.restore_modifiers(current_state)

# Writes out a custom message that you want
# Delay = the delay between each key press
# restore_state_after = restores the keys you were pressing before this function released them
# exact = not sure
# keyboard.write("Roblox and NVIDIA are drastically dying.", delay=0.1, restore_state_after=False, exact=None)

# Waits until a certain key is pressed
# Suppress just means that other applications won't receive the key press
# trigger_on_release means that it will only trigger if a key is released instead of pressed
# If there is no hotkey passed then execution will be paused forever
keyboard.wait("a", suppress=False, trigger_on_release=False)

"""
Returns a string representation of hotkey from the given key names, or the currently pressed keys if not given. This function:

normalizes names;
removes "left" and "right" prefixes;
replaces the "+" key name with "plus" to avoid ambiguity;
puts modifier keys first, in a standardized order;
sort remaining keys;
finally, joins everything with "+".
"""
print(keyboard.get_hotkey_name(["right ctrl", "left tab", "1"]))

# Blocks until a keyboard event happens, then returns that event.
print(keyboard.read_event())
sleep(1)

# Blocks until a keyboard event happens, then returns that event's name or, if missing, its scan code.
print(keyboard.read_key())
sleep(1)

# Similar to read_key(), but blocks until the user presses and releases a hotkey (or single key), then returns a string representing the hotkey pressed.
print(keyboard.read_hotkey())
sleep(1)

# Starts recording every singe key press and stores them into some list
keyboard.start_recording()
sleep(2)

# Now when you stop it, it will return a list of all keyboard events that were recorded
pressed_keys = keyboard.stop_recording()
print(pressed_keys)
sleep(2)

# Basically start_recording() but stops when you press a key that is by default set to esc
more_pressed_keys = keyboard.record()
print(more_pressed_keys)

# Plays the recorded events with a default speed_factor set to 1.0, anything less than 0 will become the maximum speed the OS (Operating System) allows
keyboard.play(more_pressed_keys)

def say_hi() -> None:
    print("hi guy >:-D")

# Triggers a function if the word is detected
keyboard.add_word_listener("boom", say_hi, triggers=["space", "enter"], match_suffix=True, timeout=5)
# Parameters: word, callback, triggers, match_suffix, and timeout
# word is the word that you want python to detect
# callback is the function that will be executed
# triggers are triggers that will cehck for a match if any of those keys are pressed
# match_suffix, basically if I type in kaboom instead of just boom it will still work
# timeout is the maximum number of seconds between typed characters before the curret word is just deleted

# Removes the word_listener using the word that you want to be detected or the handler itself
keyboard.remove_word_listener("boom")
sleep(3)

print(keyboard.get_typed_strings(keyboard.record()))
sleep(2)

# Replaces the typed text with a substituted text that is desired
keyboard.add_abbreviation("tm", "™")

# Removes abbreviation using the targetted word or its handler
keyboard.remove_abbreviation("tm")