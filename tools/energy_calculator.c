#include <stdio.h>

int main(void) {
    double power_w, hours, tariff, energy_kwh, cost;

    printf("WattWise - Device Energy Calculator\n");
    printf("Device power (watts): ");
    if (scanf("%lf", &power_w) != 1 || power_w < 0) {
        printf("Please enter a valid non-negative power value.\n");
        return 1;
    }
    printf("Hours used per day: ");
    if (scanf("%lf", &hours) != 1 || hours < 0) {
        printf("Please enter a valid non-negative number of hours.\n");
        return 1;
    }
    printf("Electricity tariff (rupees per kWh): ");
    if (scanf("%lf", &tariff) != 1 || tariff < 0) {
        printf("Please enter a valid non-negative tariff.\n");
        return 1;
    }

    energy_kwh = (power_w / 1000.0) * hours;
    cost = energy_kwh * tariff;

    printf("\nEstimated daily energy: %.3f kWh\n", energy_kwh);
    printf("Estimated daily cost:   Rs. %.2f\n", cost);
    return 0;
}
