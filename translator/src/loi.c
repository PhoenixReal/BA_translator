#include <string.h>

int do_dai_cau(const char *str) {
	size_t length = strlen(str);
	if (length < 10) {
		return 10;
	} else if (length < 30) {
		return 30;
	} else if (length < 50) {
		return 50;
	} else {
		return 100;
	}
}
