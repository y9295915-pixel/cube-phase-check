from pathlib import Path
from playwright.sync_api import sync_playwright, expect

root = Path(__file__).resolve().parent
with sync_playwright() as w:
    browser = w.chromium.launch(channel="msedge")
    p = browser.new_page(offline=True)
    p.goto((root / "index.html").as_uri())
    p.set_default_timeout(2000)
    p.locator("#file").set_input_files(root / "demo.csv")
    expect(p.locator("#status")).to_contain_text("demo.csv")
    p.select_option("#size","4")
    p.select_option("#method","Yau")
    p.click("#run")
    assert "61.000" in p.inner_text("#result")
    assert "11.48%" in p.inner_text("#result")
    assert "DNF" in p.inner_text("#issues")
    p.select_option("#method","Reduction")
    assert not p.inner_text("#result")
    p.click("#run")
    assert "分段" in p.inner_text("#status")
    for size in "4567":
        for method in ["Reduction","Hoya","Yau"]:
            p.select_option("#size",size)
            p.select_option("#method",method)
            for i in range(p.locator("#steps option").count()):
                p.select_option("#steps",index=i)
                steps=p.input_value("#steps").split()
                assert len(steps)==len(set(steps))
                assert not ("Edges" in steps and "F8E" in steps)
                assert not ("F4C" in steps and "M2C" in steps)
                assert not ("L9E" in steps and "L8E" in steps)
    def analyze(row):
        return p.evaluate("s=>analyze(s,2)", "No.;Time;Comment;Scramble;Date;P.1;P.2\r\n"+row)
    assert analyze('1;1:03.00;"a;""b""\nline";;;3;1:00.00')["ok"][0]==[3000,60000]
    for row in ["1;10;;;;5;", "1;12;;;;5;5", "1;DNF;;;;5;5", "1;10;;;;-1;11", "1;10;;;;1:60;1"]:
        assert analyze(row)["bad"] and not analyze(row)["ok"]
    for bad in ['x', 'No.;Time;Comment;Scramble;Date;P.1;P.3', '"broken']:
        assert p.evaluate("s=>{try{analyze(s,2);return false}catch{return true}}",bad)
    p.set_viewport_size({"width":375,"height":740})
    p.select_option("#size","4")
    p.select_option("#method","Yau")
    p.click("#run")
    assert p.evaluate("document.documentElement.scrollWidth<=innerWidth")
    browser.close()
    print("Edge offline UI, calculations, layouts and validation passed")
