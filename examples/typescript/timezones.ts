//@ts-ignore
import fs from "fs";

const filename: string = "timezones.json";

let tzMap: Record<string, string> = {};

function openTimezoneFile(): Record<string, string> {
  try {
    const data = fs.readFileSync(filename, "utf-8");
    return JSON.parse(data);
  } catch (err: any) {
    if (err.code === "ENOENT") {
      throw new Error(`The file ${filename} was not found.`);
    } else if (err.name === "SyntaxError") {
      throw new Error(`Error decoding JSON from ${filename}: ${err.message}`);
    } else {
      throw new Error(
        `An unexpected error occurred while reading ${filename}: ${err.message}`
      );
    }
  }
}

function getTimezone(tzid: string): string {
  if (Object.keys(tzMap).length === 0) {
    tzMap = openTimezoneFile();
  }
  if (tzMap[tzid]) {
    return tzMap[tzid];
  } else {
    throw new Error(`Timezone ID ${tzid} not found in timezone map.`);
  }
}

function main(): void {
  try {
    const tzNewYork = getTimezone("America/New_York");
    console.log("America/New_York VTIMEZONE data:\n");
    console.log(tzNewYork);

    const tzUnknown = getTimezone("Unknown/Timezone");
    console.log("Unknown/Timezone VTIMEZONE data:\n");
    console.log(tzUnknown);
  } catch (error: any) {
    console.error(`Error: ${error.message}`);
  }
}

main();
