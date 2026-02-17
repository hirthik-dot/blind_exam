from app import app

with app.app_context():
    print("\n=== Registered Routes ===")
    for rule in app.url_map.iter_rules():
        methods = ', '.join(sorted(rule.methods - {'HEAD', 'OPTIONS'}))
        print(f"{rule.endpoint:30s} {methods:20s} {rule.rule}")
