import click
import json
import datetime.time as dtt


@click.command()
@click.argument("json1", type=click.Path())
@click.argument("json2", type=click.Path())
def merge(json1, json2):
    merged = []
    with open(json1, mode="r") as fh1:
        values1 = json.load(fh1)
        with open(json2, mode="r") as fh2:
            values2 = json.load(fh2)
            for [
                voornaam1,
                familienaam1,
                pointer1,
                subgroup1,
                scanned_in1,
                scanned_out1,
                opmerkingen1,
            ], [
                voornaam2,
                familienaam2,
                pointer2,
                subgroup2,
                scanned_in2,
                scanned_out2,
                opmerkingen2,
            ] in zip(values1, values2):
                assert (voornaam1, familienaam1, pointer1, subgroup1) == (
                    voornaam2,
                    familienaam2,
                    pointer2,
                    subgroup2,
                ), "identificatiegegevens moeten matchen"
                # merge
                # indien aanwezig in beide, gebruik de vroegste voor start
                scanned_in = scanned_in1
                if scanned_in == "NVT":
                    scanned_in = scanned_in2
                elif scanned_in2 != "NVT" and scanned_in1 != "Scanned In":
                    parsed_1 = dtt.fromisoformat(scanned_in1)
                    parsed_2 = dtt.fromisoformat(scanned_in2)
                    scanned_in = min(parsed_1, parsed_2).isoformat()
                # indien aanwezig in beide, gebruik de laatste voor einde
                scanned_out = scanned_out1
                if scanned_out == "NVT":
                    scanned_out = scanned_out2
                elif scanned_out2 != "NVT" and scanned_out1 != "Scanned Out":
                    parsed_1 = dtt.fromisoformat(scanned_out1)
                    parsed_2 = dtt.fromisoformat(scanned_out2)
                    scanned_out = max(parsed_1, parsed_2).isoformat()
                new_entry = [
                    voornaam1,
                    familienaam1,
                    pointer1,
                    subgroup1,
                    scanned_in,
                    scanned_out,
                    (opmerkingen1 + opmerkingen2),
                ]
                merged.append(new_entry)
    print(json.dumps(merged))


if __name__ == "__main__":
    merge()
