#include <Arduino.h>

const int ledPin = 13; // The PIN the LED is going to be attached too. 

// Hardware Configuration
void setup()
{
  pinMode(ledPin, OUTPUT);
  pintMode(2, INPUT_PULLUP);
}

// Loop Function
void loop()
{
  int digitalVal = digitalRead(2); //read pin 2
  if(HIGH == digitalVal)
  {
    digitalWrite(ledPin,HIGH);//turn the led off
  }
  else
  {
    digitalWrite(ledPin,LOW);//turn the led on
  }
}

// Tilt Sensor State Reading
int digitalVal = digitalRead(2); // read pin 2

// LED Control Logic
if (HIGH == digitalVal)
{
  digitalWrite(ledPin, HIGH); // Turn onboard LED ON when tilted (open)
}
else
{
  digitalWrite(ledPin, LOW);  // Turn onboard LED OFF when upright (closed to GND)
}

