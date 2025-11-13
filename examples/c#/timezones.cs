

class Program
{
    private static readonly string filename = "timezones.json";
    private static Dictionary<string, string> tzMap = new Dictionary<string, string>();


    private static Dictionary<string, string> OpenTimezoneFile()
    {
        try
        {
            if (!File.Exists(filename))
            {
                throw new FileNotFoundException($"The file {filename} was not found.");
            }

            string data = File.ReadAllText(filename);
            return JsonSerializer.Deserialize<Dictionary<string, string>>(data)
                   ?? new Dictionary<string, string>();
        }
        catch (JsonException e)
        {
            throw new Exception($"Error decoding JSON from {filename}: {e.Message}");
        }
        catch (Exception e)
        {
            throw new Exception($"An unexpected error occurred while reading {filename}: {e.Message}");
        }
    }



    private static string GetTimezone(string tzid)
    {
        if (tzMap.Count == 0)
        {
            tzMap = OpenTimezoneFile();
        }

        if (tzMap.ContainsKey(tzid))
        {
            return tzMap[tzid];
        }
        else
        {
            throw new KeyNotFoundException($"Timezone ID '{tzid}' not found in timezone map.");
        }
    }

    static void Main(string[] args)
    {
        try
        {
            string tzNewYork = GetTimezone("America/New_York");
            Console.WriteLine("America/New_York VTIMEZONE data:\n");
            Console.WriteLine(tzNewYork);

            string tzUnknown = GetTimezone("Unknown/Timezone");
            Console.WriteLine("Unknown/Timezone VTIMEZONE data:\n");
            Console.WriteLine(tzUnknown);
        }
        catch (Exception e)
        {
            Console.WriteLine($"Error: {e.Message}");
        }
    }

}