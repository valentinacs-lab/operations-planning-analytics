let
    Source = Csv.Document(File.Contents("C:\ruta\data\tasks.csv"), [Delimiter=",", Encoding=65001]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Promoted, {{"planned_start", type date}, {"planned_end", type date}, {"actual_start", type date}, {"actual_end", type date},
        {"planned_cost", type number}, {"actual_cost", type number}, {"planned_hours", Int64.Type}, {"actual_hours", Int64.Type}, {"rework_rate", type number}})
in
    Typed
// Repite para weekly_progress.csv (week = date; planned_value, earned_value, actual_cost = number).
