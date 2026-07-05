# Timetable

This is a application made by Python, and it can show your timetable at the top of the screen.

## What is it like?

Here is a screenshot taken when the application was running.
![screenshot](https://www.image2url.com/r2/default/images/1783254386680-7ba3958b-2089-43f1-8a36-915208013683.png)

## How can I set it?

### config.json

Modify `config.json` to set the settings. You can choose font and font size you like.

Here is an example:

```json
{
  "font": "Microsoft Yahei",
  "font-size": 16
}
```

### timetable.json

Append a file named `timetable.json` to set the timetable.

#### Notice

+ The top-level element must be an object.
+ Use uppercase words like `SUN` and `MON` to specify the day

You can know more from the example.

Here is the example:

```json
{
  "SUN": [
    { "Event 1": [[8, 0], [8, 40]] },          // It means Event 1 starts at 8:00 and ends at 8:40 every Sunday
    { "Event 2": [[8, 40], [9, 10]] },
    { "Event 3": [[9, 10], [9, 50]] },
    { "Event 4": [[10, 0], [10, 40]] },
    { "Supper": [[18, 0], [19, 0]] }
  ],
  "MON": [
    { "Event 1": [[8, 0], [10, 0]] },
    { "Event 2": [[10, 0], [12, 0]] },
    { "Party": [[21, 00], [22, 00]] }
  ],
  ...(omission)
}
```

## How can I use it?

Run the application, and a window will be created at the top of the screen.

Click the window to play with it. It doesn't wanna be catched by you so it escapes. (*´Д｀)

Click the button which has a `CLOSE` on it when you don't wanna play with the window. (ToT)/~~~
