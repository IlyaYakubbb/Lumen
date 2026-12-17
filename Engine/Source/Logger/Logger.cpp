#include "Logger.h"
#include "Core/Utility.h"

#include <spdlog/logger.h>
#include <spdlog/sinks/stdout_color_sinks.h>

// console settings ->
namespace
{
constexpr auto c_logPattern = "[%^%l%$] %v";

constexpr spdlog::level::level_enum toSpdlogLevel(Lumen::LogVerbosity verbosity)
{
    switch (verbosity)
    {
        case Lumen::LogVerbosity::Display: return spdlog::level::info;
        case Lumen::LogVerbosity::Warning: return spdlog::level::warn;
        case Lumen::LogVerbosity::Error: return spdlog::level::err;
        case Lumen::LogVerbosity::Fatal: return spdlog::level::critical;
        case Lumen::LogVerbosity::NoLogging: return spdlog::level::off;
    }
    return spdlog::level::off;
}
}  // namespace

namespace Lumen
{
// implementation ->
class Logger::Impl
{
public:
    Impl(const Impl&)            = delete;
    Impl& operator=(const Impl&) = delete;
    Impl(Impl&&)                 = delete;
    Impl& operator=(Impl&&)      = delete;

    Impl()
    {
        const auto consoleSink = std::make_shared<spdlog::sinks::stdout_color_sink_mt>();
        m_consoleLogger        = std::make_unique<spdlog::logger>("Lumen", consoleSink);
        m_consoleLogger->set_pattern(c_logPattern);
        m_consoleLogger->flush_on(spdlog::level::critical);
    }

    void log(LogVerbosity verbosity, std::string_view message) const
    {
        m_consoleLogger->log(toSpdlogLevel(verbosity), message);
        if (verbosity == LogVerbosity::Fatal)
        {
            LUMEN_PLATFORM_BREAK();
        }
    }

private:
    std::unique_ptr<spdlog::logger> m_consoleLogger;
};

// interface ->
Logger::Logger() : m_impl(std::make_unique<Impl>()) {}
Logger::~Logger() = default;

Logger& Logger::getInstance()
{
    static Logger instance;
    return instance;
}

void Logger::log(const LogCategory& category,      //
    LogVerbosity                    verbosity,     //
    std::string_view                message,       //
    bool                            showLocation,  //
    std::source_location            location) const
{
    if (verbosity == LogVerbosity::NoLogging)
    {
        return;
    }

    const auto formatted = showLocation
                               ? std::format("[{}] [{}:{}] {}", category.name(), location.function_name(), location.line(), message)
                               : std::format("[{}] {}", category.name(), message);
    m_impl->log(verbosity, formatted);
}
}  // namespace Lumen
