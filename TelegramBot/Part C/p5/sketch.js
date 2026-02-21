
// Create some variables for later
let x,y,smallestDimension,closedCurtain,openCurtain

let tellingAStory = false

let storyImage, storyAudio
let curtainCloseTimer

let connected = false

// Loads the images for the page is shown
function preload() {
  closedCurtain = loadImage("./images/no_image.png")
  openCurtain = loadImage("./images/image.png")
}


function setup() {
  // Create a full screen canvas
  createCanvas(window.innerWidth, window.innerHeight);

  // Dark gray background
  background(40)



  // -- DRAWING THE IMAGE BOX --
  // the image is 1024x1024 but our screen might be smaller so first lets find the smallest dimension.
  // we do this my taking the minimum from the width, height or 1024.
  smallestDimension = min(width, min(height, 1024))

  // Now we need to center the image. For this we need to find the top left x and y coordinates of where it should go.
  // lets find the x first. We do this by taking the center of the screen and subtracting half of the smallest dimension.
  x = width / 2 - smallestDimension / 2
  // The y is similar but here we use the height.
  y = height / 2 - smallestDimension / 2 

  // Now we can draw the border
  // We don't want a fill
  noFill()
  // The border should be white
  stroke("black")
  // And we want lines of 3px wide
  strokeWeight(3)
  // now we use the previously calculated points to draw it 
  rect(x, y, smallestDimension, smallestDimension)

  // Draw the closed curtains as there is no story to tell yet
  noStory()

  // -- CONNECTION STATUS --
  if (connected) {
    fill("green")
    rect(0,0,10,10)
  } else {
    fill("red")
    rect(0,0,10,10)
  }
  

  // Do not run the draw function as we only want to draw things when there is an update
  noLoop()
}

// This function will close the curtain on the canvas
function noStory() {
  // Save all the current drawing settings like colors and line sizes.
  push()

  // Draw the closed curtains.
  image(closedCurtain, x, y, smallestDimension, smallestDimension)

  // Restore the saved drawing settings.
  pop()
}


// This function will start a story.
// It assumes that the variables storyAudio and stroyImage contain the audio and image for story that should be told.
function startStory() {
  // Save all the current drawing settings like colors and line sizes
  push()

  // Draw the story image (if it exists).
  if (storyImage){
    image(storyImage, x, y, smallestDimension, smallestDimension)
  } else {
    fill("black")
    rect(x,y,smallestDimension,smallestDimension)
  }
  // Draw the open curtains. This should happen after drawing the story image.
  image(openCurtain, x, y, smallestDimension, smallestDimension)

  // Ready the story audio (if it exists).
  if (storyAudio){
    // Add an event for when the audio is done playing.
    storyAudio.onended(() => {
      // After 2 seconds run the following code.
      curtainCloseTimer = setTimeout(() => {
        tellingAStory = false
        // Move back to the non story view.
        noStory()
      }, 2000)
    })
    // Start the audio of the story
    storyAudio.play()
  }
  tellingAStory = true

  // Restore the saved drawing settings
  pop()
}

// Load the story with the given story id.
// it looks in the story folder for an image and audio file with the given story id.
async function loadStory(storyId) {

  // load the image
  storyImage = await waitLoadImage(`./story/${storyId}-image.jpg`)
  // load the audio
  storyAudio = await waitLoadSound(`./story/${storyId}-audio.mp3`)
  // The await keyword is a special option in javascript that ensures the code waits for it to be ready before moving on.
  // note that we can only use "await" in a function that has the label "async" and on operations that support it.
  // Start a story when all is loaded
  startStory()
}

// Load the story saved in the example story folder.
async function loadExampleStory() {
  // load the image
  storyImage = await waitLoadImage("./example_story/image.jpg")
  // load the audio
  storyAudio = await waitLoadSound("./example_story/audio.mp3")
  // The await keyword is a special option in javascript that ensures the code waits for it to be ready before moving on.
  // note that we can only use "await" in a function that has the label "async" and on operations that support it.
  // Start a story when all is loaded
  startStory()
}


// This checks for key presses.
// To check the code of a key you can use this website: https://www.toptal.com/developers/keycode
// You can use this function as a way to test/debug things
// Or you can add user interaction through the keyboard.
function keyPressed() {
  // Print the key to the console
  console.log(keyCode);

  // Check for the space key.
  if (keyCode === 32) {
    // Retell the story if the space key is pressed
    if (tellingAStory) {
      tellingAStory = false
      
      // Stop the audio if it exists
      if (storyAudio){
        clearTimeout(curtainCloseTimer)
        storyAudio.stop()
      }
      noStory()
    } else {
      tellingAStory = true
      startStory()
    }
  }

  // Check for the "e" key.
  if (keyCode === 69) {
    // Play the example story.
    if (tellingAStory) {
      tellingAStory = false
      
      // Stop the audio if it exists
      if (storyAudio){
        clearTimeout(curtainCloseTimer)
        storyAudio.stop()
      }
      noStory()
    }
    tellingAStory = true
    loadExampleStory()
  }
}


// Code to connect the main.py code to p5
// Start a connection with the local computer on port 8765
const connection = new WebSocket("ws://localhost:8765")

// Check if the connection is open, if so tell us about it in the console (the inspect elements menu (F12))
connection.addEventListener("open", (event) => {
  connected = true
  console.log("Connected!")
})

// Check if the connection closed, if so tell us about it in the console (the inspect elements menu (F12)) 
connection.addEventListener("close", () => {
  fill("red")
  rect(0,0,10,10)
  console.log("Disconnected!")
})

// Listen for messages send from the main.py code.
connection.addEventListener("message", (event) => {
  // Log the message to the console for debug purposes.
  // if everything works you can remove this line
  console.log(`Message: ${event.data}`);

  // Check if the message we got from main.py contains the phrase: "New story"
  if (String(event.data).includes("New story")){
    // Get the story Id from the message
    // first by splitting it on "[" creating a list: ["New story ", "xxxxxx]"]
    // and then we spilt the second part on "]" creating a list ["xxxxxx"]
    const storyId = event.data.split("[")[1].split("]")[0]
    // If so, load the new story!
    loadStory(storyId)
  }
})


// Some helper code to make loading sounds an images easier.
// You don't have to understand any of this. Just know that this makes the "await" option possible.
function waitLoadImage(url) {
  return new Promise((resolve, failure) => {
      loadImage(url, (img) => {
        resolve(img)
      }, (fail)=> {
        failure(fail)
      })
  })
}

function waitLoadSound(url) {
  return new Promise((resolve, failure) => {
    loadSound(url, (sound) => {
      resolve(sound)
    }, (fail)=> {
      failure(fail)
    })
  })
}