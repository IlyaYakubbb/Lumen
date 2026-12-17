#include "Logger/Logger.h"

#include <cstdlib>

DEFINE_LOG_CATEGORY_STATIC(LogSandBox)

int main()
{
    LUMEN_LOG(LogSandBox, NoLogging, "This message should be hidden");
    LUMEN_LOG(LogSandBox, Display, "Starting {}", "SandBox");
    LUMEN_LOG(LogSandBox, Warning, "Test warning");
    LUMEN_LOG(LogSandBox, Error, "Test error");

    LUMEN_LOG_DEBUG(LogSandBox, Display, "Display with location");
    LUMEN_LOG_DEBUG(LogSandBox, Warning, "Warning with location");
    LUMEN_LOG_DEBUG(LogSandBox, Error, "Error with location");

    return EXIT_SUCCESS;
}
