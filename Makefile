.PHONY: check mock test tree package

check:
	./OICAutomation.sh check

mock:
	./OICAutomation.sh mock-server

test:
	./tests/smoke/test_all_capabilities.sh

tree:
	find . -maxdepth 4 -type d | sort

package:
	cd .. && zip -r AIOICEngine_StarterKit.zip AIOICEngine_StarterKit -x "*.git*"
