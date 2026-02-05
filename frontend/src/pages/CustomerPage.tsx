
import { MessageDock } from "@/components/ui/message-dock";

export function CustomerPage() {
    return (
        <div className="min-h-screen w-full bg-[#111111] relative overflow-hidden text-white flex flex-col items-center justify-center">
            <h1 className="text-4xl font-bold mb-8">Customer Website</h1>
            <p className="text-gray-400 mb-8">Welcome back!</p>

            {/* Message Dock */}
            <MessageDock
                theme="dark"
                onMessageSend={(msg, char) => console.log(`Sent to ${char.name}: ${msg}`)}
            />
        </div>
    );
}
