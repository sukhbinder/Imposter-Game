# Imposter Game

A fun and engaging web-based party game where players work together to identify the imposter in their group. The game is designed as a Progressive Web App (PWA), allowing it to be installed and played offline on any device.

Created with the help from [Jules](https://jules.google.com/u/2/session/11367316553016280128)

## How to Play

1. **Setup**: Add 3 or more players to the game by entering their names.
2. **Secret Word**: Each player takes a turn to see the secret word on their device.
3. **The Imposter**: One randomly selected player is the "Imposter" and will NOT see the secret word.
4. **Discussion**: After all players have had their turn, they can discuss and try to identify who the imposter is.
5. **Reveal**: Click "Reveal Imposter" to see which player was the imposter.

## Features

- **Progressive Web App (PWA)**: Installable on mobile and desktop devices
- **Offline Support**: Play without an internet connection after initial load
- **Simple Interface**: Clean, responsive design that works on all devices
- **Player Management**: Add and remove players before starting the game
- **Persistent Data**: Player names and game words are saved in browser storage
- **Customizable Words**: The game includes over 400 default words across various categories

## Technologies Used

- HTML5
- CSS3
- JavaScript (Vanilla)
- Service Workers for PWA functionality
- Local Storage for data persistence

## Installation

1. Clone or download this repository to your local machine
2. Open `index.html` in your web browser
3. Alternatively, host the files on a web server to access from multiple devices

### Installing as an App

On mobile devices:
- Open the game in Safari (iOS) or Chrome (Android)
- Tap the share button and select "Add to Home Screen"

On desktop:
- Chrome: More tools → Create shortcut → Add
- Edge: Apps → Install this site as an app

## File Structure

- `index.html` - Main game interface and logic
- `manifest.json` - PWA configuration file
- `service-worker.js` - Caching and offline functionality
- `generate_icons.py` - Python script to create PWA icons
- `icon-192.png` - Small PWA icon
- `icon-512.png` - Large PWA icon

## Customization

### Adding New Words

The game comes with 400+ default words across various categories. To add your own words:

1. Open `index.html` in a text editor
2. Locate the `defaultWords` array in the JavaScript section
3. Add your new words to the list

### Changing Theme Colors

The game uses CSS variables for theming. Modify these in the `<style>` section of `index.html`:

```css
:root {
    --primary-color: #1a1a1a;     /* Background color */
    --secondary-color: #2d2d2d;   /* Container background */
    --accent-color: #007bff;      /* Button and highlight color */
    --text-color: #ffffff;        /* Text color */
    --border-color: #444;         /* Border color */
}
```

### Regenerating Icons

To create new icons with different colors:

1. Install PIL (Pillow): `pip install Pillow`
2. Modify the `generate_icons.py` script with your desired color
3. Run the script: `python generate_icons.py`

## Browser Support

The game works on all modern browsers that support:
- Service Workers (for PWA functionality)
- Local Storage (for saving game data)
- Modern CSS (variables, flexbox)

## Contributing

This is a solo project for a fun party game, but contributions are welcome! Feel free to:
- Fork the repository
- Create an issue to report bugs or suggest features
- Submit pull requests for improvements

## License

This project is open source and available under the MIT License.

## Game Categories

The game includes words from various categories such as:
- Fruits and vegetables
- Foods and drinks
- Vehicles and transportation
- Animals and nature
- Emotions and actions
- School and work
- Colors and shapes
- Seasons and time
- And many more!
